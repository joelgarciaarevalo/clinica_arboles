# controllers/clinica_controller.py
import time
from models.cita import Cita
from models.abb import ABB
from models.arn import ARN

class ClinicaController:
    """
    Controlador que gestiona la lógica de la clínica.
    Usa dos estructuras: ABB (sin balanceo) y ARN (auto-balanceado)
    para comparar rendimiento y comportamiento.
    """
    def __init__(self):
        # Inicializamos ambos árboles
        self.abb = ABB()
        self.arn = ARN()
        # Reiniciamos el contador de IDs para pruebas limpias
        Cita._id_counter = 1

    def insertar_cita(self, nombre, hora, prioridad, motivo):
        """
        Inserta una cita en AMBOS árboles y devuelve métricas de rendimiento.
        :return: dict con tiempos, alturas y estado
        """
        try:
            cita = Cita(nombre, hora, prioridad, motivo)
        except ValueError as e:
            return {"error": str(e)}

        # Medimos tiempo de inserción en ABB
        start = time.perf_counter()
        self.abb.insertar(cita)
        tiempo_abb = time.perf_counter() - start

        # Medimos tiempo de inserción en ARN
        start = time.perf_counter()
        self.arn.insertar(cita)
        tiempo_arn = time.perf_counter() - start

        return {
            "exito": True,
            "cita": cita,
            "tiempos": {
                "abb": round(tiempo_abb * 1000, 4),    # en ms
                "arn": round(tiempo_arn * 1000, 4)
            },
            "alturas": {
                "abb": self.abb.altura(),
                "arn": self.arn.altura()
            }
        }

    def buscar_cita(self, hora, prioridad=3):
        """
        Busca una cita por hora y prioridad en ambos árboles.
        """
        start = time.perf_counter()
        cita_abb = self.abb.buscar(hora, prioridad)
        tiempo_abb = time.perf_counter() - start

        start = time.perf_counter()
        cita_arn = self.arn.buscar(hora, prioridad)
        tiempo_arn = time.perf_counter() - start

        return {
            "abb": {"cita": cita_abb, "tiempo_ms": round(tiempo_abb * 1000, 4)},
            "arn": {"cita": cita_arn, "tiempo_ms": round(tiempo_arn * 1000, 4)},
            "coinciden": (cita_abb is not None) == (cita_arn is not None)
        }

    def buscar_rango(self, hora_inicio, hora_fin):
        """
        Busca todas las citas en un rango de horas en ambos árboles.
        """
        start = time.perf_counter()
        citas_abb = self.abb.buscar_rango(hora_inicio, hora_fin)
        tiempo_abb = time.perf_counter() - start

        start = time.perf_counter()
        citas_arn = self.arn.buscar_rango(hora_inicio, hora_fin)
        tiempo_arn = time.perf_counter() - start

        return {
            "abb": {"citas": citas_abb, "tiempo_ms": round(tiempo_abb * 1000, 4), "cantidad": len(citas_abb)},
            "arn": {"citas": citas_arn, "tiempo_ms": round(tiempo_arn * 1000, 4), "cantidad": len(citas_arn)},
            "coinciden": set(c.id for c in citas_abb) == set(c.id for c in citas_arn)
        }

    def eliminar_cita(self, hora, prioridad=3):
        """
        Elimina una cita (solo del ABB por ahora; ARN sin eliminación para simplificar).
        """
        exito_abb = self.abb.eliminar(hora, prioridad)
        # Nota: ARN no implementa eliminación → lo dejamos como ejercicio avanzado
        return {
            "abb_eliminado": exito_abb,
            "arn_no_implementado": True
        }

    def obtener_agenda_completa(self):
        """
        Devuelve todas las citas (inorden) de ambos árboles.
        """
        return {
            "abb": self.abb.listar_inorden(),
            "arn": self.arn.listar_inorden()
        }

    def obtener_alturas(self):
        """
        Devuelve alturas actuales (útil para comparar balanceo).
        """
        return {
            "abb": self.abb.altura(),
            "arn": self.arn.altura()
        }

    def limpiar_datos(self):
        """
        Reinicia ambos árboles y el contador de IDs.
        """
        self.abb = ABB()
        self.arn = ARN()
        Cita._id_counter = 1
        return {"mensaje": "Árboles reiniciados"}

    def generar_datos_prueba(self, n=100, tipo="ordenado"):
        """
        Genera datos de prueba para comparar rendimiento.
        - 'ordenado': 08:00, 08:10, 08:20... → peor caso para ABB
        - 'aleatorio': horas y prioridades al azar
        - 'inverso': 18:00, 17:50... → también desbalancea ABB
        """
        import random
        from datetime import time, timedelta

        self.limpiar_datos()

        base = time(8, 0)  # 8:00 AM
        citas = []

        if tipo == "ordenado":
            for i in range(n):
                delta = timedelta(minutes=10 * i)
                hora = time((base.hour + delta.seconds // 3600) % 24,
                            (base.minute + (delta.seconds // 60) % 60))
                prioridad = random.randint(1, 5)
                citas.append(Cita(f"Paciente_{i+1}", hora.strftime("%H:%M"), prioridad))
        elif tipo == "aleatorio":
            for i in range(n):
                h = random.randint(8, 17)
                m = random.randint(0, 5) * 10  # 0,10,20,30,40,50
                prioridad = random.randint(1, 5)
                citas.append(Cita(f"Paciente_{i+1}", f"{h:02d}:{m:02d}", prioridad))
        elif tipo == "inverso":
            for i in range(n-1, -1, -1):
                delta = timedelta(minutes=10 * i)
                hora = time((base.hour + delta.seconds // 3600) % 24,
                            (base.minute + (delta.seconds // 60) % 60))
                prioridad = random.randint(1, 5)
                citas.append(Cita(f"Paciente_{n-i}", hora.strftime("%H:%M"), prioridad))

        # Insertamos en ambos árboles y medimos tiempos totales
        start = time.perf_counter()
        for c in citas:
            self.abb.insertar(c)
        tiempo_abb = time.perf_counter() - start

        start = time.perf_counter()
        for c in citas:
            self.arn.insertar(c)
        tiempo_arn = time.perf_counter() - start

        return {
            "cantidad": n,
            "tipo": tipo,
            "tiempos_ms": {
                "abb": round(tiempo_abb * 1000, 2),
                "arn": round(tiempo_arn * 1000, 2)
            },
            "alturas": {
                "abb": self.abb.altura(),
                "arn": self.arn.altura()
            }
        }
from datetime import datetime, time

class Cita:

    """Clase que representa una cita médica. Se usa como valor en los nodos de los arboles"""

    _id_counter = 1 # Contador estatico de IDs para asignar IDs únicos a cada cita

    def __init__(self, nombre: str, hora_str: str, prioridad: int = 3, motivo: str = " "):
        
        """ Inizializa una nueva cita médica."""
        
        # Validacion (comprueba que la prioridad esté entre 1 y 5)
        if not (1 <= prioridad <= 5):
            raise ValueError("La prioridad debe estar entre 1 y 5.")

        try: 
            # Convertimos la hora a objeto time 10:30 -> time(10, 30)
            h, m = map (int, hora_str.split(":"))
            self.hora = time(h, m)
        except Exception as e:
            raise ValueError(f"Hora invalida '{hora_str}'. Use formato HH:MM.") from e 

        self.id = Cita._id_counter
        Cita._id_counter += 1
        self.nombre = nombre.strip()
        self.prioridad = prioridad
        self.motivo = motivo.strip()

    def clave_orden(self):
        
        """ Devuelve la clave usada para ordenar en los arboles: (hora, prioridad) -> Si es la misma hora
         la prioridad decide el orden."""
        return (self.hora, self.prioridad)
    
    def __repr__(self):

        """Representacion para depuracion y consola"""
        return (f"Cita(ID={self.id}, {self.hora.strftime('%H:%M')}, {self.nombre}, P{self.prioridad})")
    
    def __str__(self):

        """Representacion para usuario final"""
        return (f"{self.hora.strftime('%H:%M')} | {self.nombre} (P{self.prioridad}) - {self.motivo or 'Sin motivo'}")

# models/arn.py
from enum import Enum

class Color(Enum):
    ROJO = "ROJO"
    NEGRO = "NEGRO"

class NodoARN:
    """
    Nodo para Árbol Rojo-Negro.
    Incluye color y referencia al padre (necesario para balanceo).
    """
    def __init__(self, cita, color=Color.ROJO, padre=None):
        self.cita = cita
        self.color = color
        self.padre = padre
        self.izq = None
        self.der = None

    def __repr__(self):
        return f"Nodo({self.cita}, {self.color.value})"


class ARN:
    """
    Árbol Rojo-Negro (solo inserción y búsqueda por ahora).
    Reglas:
    1. Nodo raíz es negro.
    2. Hojas (NIL) son negras (simulamos con None o nodo centinela; aquí usamos None y manejamos con cuidado).
    3. Si un nodo es rojo, sus hijos son negros.
    4. Todo camino de un nodo a sus hojas NIL tiene igual número de nodos negros.
    """
    def __init__(self):
        self.raiz = None

    def insertar(self, cita):
        """
        Inserta una cita y corrige el árbol para mantener las propiedades ARN.
        """
        nuevo_nodo = NodoARN(cita, color=Color.ROJO)
        # Paso 1: Insertar como en ABB
        self.raiz = self._insertar_abb(self.raiz, nuevo_nodo, None)
        # Paso 2: Corregir las propiedades ARN
        self._corregir_insercion(nuevo_nodo)

    def _insertar_abb(self, nodo, nuevo, padre):
        """
        Inserción estilo ABB, pero construye nodos ARN y asigna padre.
        """
        if nodo is None:
            nuevo.padre = padre
            return nuevo

        clave_nueva = nuevo.cita.clave_orden()
        clave_actual = nodo.cita.clave_orden()

        if clave_nueva < clave_actual:
            nodo.izq = self._insertar_abb(nodo.izq, nuevo, nodo)
        elif clave_nueva > clave_actual:
            nodo.der = self._insertar_abb(nodo.der, nuevo, nodo)
        else:
            nodo.cita = nuevo.cita  # actualizamos

        return nodo

    def _corregir_insercion(self, nodo):
        
        """
        Corrige el árbol después de insertar un nodo ROJO.
        Casos:
        1. Nodo es raíz → pintarlo NEGRO.
        2. Padre es NEGRO → OK.
        3. Padre es ROJO → hay violación → corregir con recolor y rotaciones.
        """
        while nodo != self.raiz and nodo.padre.color == Color.ROJO:
            
            # Determinar si el padre es hijo izquierdo o derecho del abuelo
            if nodo.padre == nodo.padre.padre.izq:
                tio = nodo.padre.padre.der  # hermano del padre

                # Caso 1: Tío es ROJO → recolor
                if tio and tio.color == Color.ROJO:
                    nodo.padre.color = Color.NEGRO
                    tio.color = Color.NEGRO
                    nodo.padre.padre.color = Color.ROJO
                    nodo = nodo.padre.padre

                else:
                    # Caso 2: Nodo es hijo derecho → rotar izquierda
                    if nodo == nodo.padre.der:
                        nodo = nodo.padre
                        self._rotar_izquierda(nodo)
                    # Caso 3: Nodo es hijo izquierdo → rotar derecha
                    nodo.padre.color = Color.NEGRO
                    nodo.padre.padre.color = Color.ROJO
                    self._rotar_derecha(nodo.padre.padre)

            else:
                # Simétrico: padre es hijo derecho
                tio = nodo.padre.padre.izq

                if tio and tio.color == Color.ROJO:
                    nodo.padre.color = Color.NEGRO
                    tio.color = Color.NEGRO
                    nodo.padre.padre.color = Color.ROJO
                    nodo = nodo.padre.padre

                else:
                    if nodo == nodo.padre.izq:
                        nodo = nodo.padre
                        self._rotar_derecha(nodo)
                    nodo.padre.color = Color.NEGRO
                    nodo.padre.padre.color = Color.ROJO
                    self._rotar_izquierda(nodo.padre.padre)

        # Regla 1: raíz siempre negra
        self.raiz.color = Color.NEGRO

    def _rotar_izquierda(self, x):

        """Rotación izquierda alrededor de x"""

        y = x.der
        x.der = y.izq
        if y.izq:
            y.izq.padre = x
        y.padre = x.padre
        if x.padre is None:
            self.raiz = y
        elif x == x.padre.izq:
            x.padre.izq = y
        else:
            x.padre.der = y
        y.izq = x
        x.padre = y

    def _rotar_derecha(self, y):

        """Rotación derecha alrededor de y"""

        x = y.izq
        y.izq = x.der
        if x.der:
            x.der.padre = y
        x.padre = y.padre
        if y.padre is None:
            self.raiz = x
        elif y == y.padre.izq:
            y.padre.izq = x
        else:
            y.padre.der = x
        x.der = y
        y.padre = x

    # ========== Operaciones de consulta (igual que ABB) ==========

    def buscar(self, hora_str, prioridad=3):
        from datetime import time
        try:
            h, m = map(int, hora_str.split(':'))
            clave = (time(h, m), prioridad)
        except:
            return None
        nodo = self._buscar_rec(self.raiz, clave)
        return nodo.cita if nodo else None

    def _buscar_rec(self, nodo, clave):
        if nodo is None:
            return None
        clave_actual = nodo.cita.clave_orden()
        if clave == clave_actual:
            return nodo
        elif clave < clave_actual:
            return self._buscar_rec(nodo.izq, clave)
        else:
            return self._buscar_rec(nodo.der, clave)

    def buscar_rango(self, hora_inicio_str, hora_fin_str):
        from datetime import time
        try:
            hi = time(*map(int, hora_inicio_str.split(':')))
            hf = time(*map(int, hora_fin_str.split(':')))
        except:
            return []
        resultado = []
        self._buscar_rango_rec(self.raiz, hi, hf, resultado)
        return resultado

    def _buscar_rango_rec(self, nodo, hi, hf, resultado):
        if nodo is None:
            return
        hora_nodo = nodo.cita.hora
        if hora_nodo >= hi:
            self._buscar_rango_rec(nodo.izq, hi, hf, resultado)
        if hi <= hora_nodo <= hf:
            resultado.append(nodo.cita)
        if hora_nodo <= hf:
            self._buscar_rango_rec(nodo.der, hi, hf, resultado)

    def altura(self):
        return self._altura_rec(self.raiz)

    def _altura_rec(self, nodo):
        if nodo is None:
            return 0
        return 1 + max(self._altura_rec(nodo.izq), self._altura_rec(nodo.der))

    def listar_inorden(self):
        resultado = []
        self._inorden_rec(self.raiz, resultado)
        return resultado

    def _inorden_rec(self, nodo, resultado):
        if nodo:
            self._inorden_rec(nodo.izq, resultado)
            resultado.append(nodo.cita)
            self._inorden_rec(nodo.der, resultado)

    def imprimir_arbol(self, nodo=None, nivel=0, prefijo="Raíz: "):
        if nodo is None:
            nodo = self.raiz
        if nodo is None:
            return "Árbol vacío"
        resultado = []
        if nodo.der:
            resultado.extend(self.imprimir_arbol(nodo.der, nivel + 1, "    Derecha: "))
        color = nodo.color.value[0]  # 'R' o 'N'
        resultado.append(" " * (nivel * 4) + prefijo + f"[{color}] {nodo.cita}")
        if nodo.izq:
            resultado.extend(self.imprimir_arbol(nodo.izq, nivel + 1, "    Izquierda: "))
        return resultado if nivel > 0 else "\n".join(resultado)
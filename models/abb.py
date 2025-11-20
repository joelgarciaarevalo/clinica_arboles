class NodoABB:

    """ Nodo para el Árbol Binario de Búsqueda (ABB).
    Almacena una Cita y tiene referencias a izquierda/derecha. """

    def __init__(self, cita):
        self.cita = cita              # Valor: objeto Cita
        self.izq = None               # Hijo izquierdo
        self.der = None               # Hijo derecho


class ABB:

    """ Árbol Binario de Búsqueda (sin balanceo).
    Ordena por cita.clave_orden() = (hora, prioridad)"""

    def __init__(self):
        self.raiz = None

    def insertar(self, cita):

        """Inserta una cita en el árbol. Llama a la versión recursiva."""

        self.raiz = self._insertar_rec(self.raiz, cita)

    def _insertar_rec(self, nodo, cita):

        """ Versión recursiva de inserción.
        :param nodo: nodo actual en la recursión (puede ser None)
        :param cita: cita a insertar
        :return: nuevo subárbol raíz (actualizado) """

        # Caso base: llegamos a un "hueco"
        if nodo is None:
            return NodoABB(cita)

        # Obtenemos claves para comparar
        clave_nueva = cita.clave_orden()
        clave_actual = nodo.cita.clave_orden()

        # Si la nueva cita es "menor", va a la izquierda
        if clave_nueva < clave_actual:
            nodo.izq = self._insertar_rec(nodo.izq, cita)
        # Si es "mayor", va a la derecha
        elif clave_nueva > clave_actual:
            nodo.der = self._insertar_rec(nodo.der, cita)
        # Si son iguales → actualizamos (o ignoramos; aquí actualizamos por simplicidad)
        else:
            nodo.cita = cita

        return nodo  # Devolvemos el nodo (sin cambios en estructura)

    def buscar(self, hora_str, prioridad=3):

        """ Busca una cita por hora y prioridad.
        :return: Cita encontrada o None """

        try:
            from datetime import time
            h, m = map(int, hora_str.split(':'))
            clave = (time(h, m), prioridad)
        except:
            return None

        nodo = self._buscar_rec(self.raiz, clave)
        return nodo.cita if nodo else None

    def _buscar_rec(self, nodo, clave):

        """Búsqueda recursiva por clave (hora, prioridad)"""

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

        """Devuelve lista de citas cuya hora está en [inicio, fin] (prioridad no importa para rango).
        :return: list[Cita]"""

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

        """ Recorrido inorden filtrado por rango de horas.
        Aprovecha que el ABB está ordenado: si nodo.hora < hi → no revisar izq; si > hf → no revisar der."""

        if nodo is None:
            return

        hora_nodo = nodo.cita.hora

        # Si la hora del nodo es mayor o igual al inicio, puede haber nodos válidos a la izquierda
        if hora_nodo >= hi:
            self._buscar_rango_rec(nodo.izq, hi, hf, resultado)

        # Si la hora está en rango, la agregamos
        if hi <= hora_nodo <= hf:
            resultado.append(nodo.cita)

        # Si la hora del nodo es menor o igual al fin, puede haber nodos válidos a la derecha
        if hora_nodo <= hf:
            self._buscar_rango_rec(nodo.der, hi, hf, resultado)

    def eliminar(self, hora_str, prioridad=3):

        """ Elimina una cita por clave (hora, prioridad). Implementa los 3 casos clásicos. """

        try:
            from datetime import time
            h, m = map(int, hora_str.split(':'))
            clave = (time(h, m), prioridad)
        except:
            return False

        self.raiz, eliminado = self._eliminar_rec(self.raiz, clave)
        return eliminado

    def _eliminar_rec(self, nodo, clave):

        """ Elimina recursivamente. Retorna (nuevo_nodo, fue_eliminado)"""

        if nodo is None:
            return None, False

        clave_actual = nodo.cita.clave_orden()

        if clave < clave_actual:
            nodo.izq, ok = self._eliminar_rec(nodo.izq, clave)
            return nodo, ok
        
        elif clave > clave_actual:
            nodo.der, ok = self._eliminar_rec(nodo.der, clave)
            return nodo, ok
        
        else:
            # Caso 1: nodo sin hijos
            if nodo.izq is None and nodo.der is None:
                return None, True
            
            # Caso 2: un solo hijo
            elif nodo.izq is None:
                return nodo.der, True
            elif nodo.der is None:
                return nodo.izq, True
            
            # Caso 3: dos hijos → buscamos el sucesor inorden (mínimo del subárbol derecho)
            else:
                sucesor = self._minimo(nodo.der)
                nodo.cita = sucesor.cita  # copiamos los datos
                nodo.der, _ = self._eliminar_rec(nodo.der, sucesor.cita.clave_orden())
                return nodo, True

    def _minimo(self, nodo):

        """Encuentra el nodo con menor clave en un subárbol"""

        while nodo.izq is not None:
            nodo = nodo.izq
        return nodo

    def altura(self):

        """Calcula la altura del árbol (niveles desde raíz hasta hoja más profunda)"""

        return self._altura_rec(self.raiz)

    def _altura_rec(self, nodo):
        if nodo is None:
            return 0
        return 1 + max(self._altura_rec(nodo.izq), self._altura_rec(nodo.der))

    def listar_inorden(self):

        """Devuelve todas las citas en orden cronológico (inorden)"""

        resultado = []
        self._inorden_rec(self.raiz, resultado)
        return resultado

    def _inorden_rec(self, nodo, resultado):
        if nodo:
            self._inorden_rec(nodo.izq, resultado)
            resultado.append(nodo.cita)
            self._inorden_rec(nodo.der, resultado)

    def imprimir_arbol(self, nodo=None, nivel=0, prefijo="Raíz: "):

        """ Genera una representación en texto del árbol (para depuración o consola).
        Muestra la estructura con sangría."""

        if nodo is None:
            nodo = self.raiz
        if nodo is None:
            return "Árbol vacío"

        resultado = []
        if nodo.der:
            resultado.extend(self.imprimir_arbol(nodo.der, nivel + 1, "    Derecha: "))
        resultado.append(" " * (nivel * 4) + prefijo + str(nodo.cita))
        if nodo.izq:
            resultado.extend(self.imprimir_arbol(nodo.izq, nivel + 1, "    Izquierda: "))
        return resultado if nivel > 0 else "\n".join(resultado)
## Autores

Joel Garcia - Laura Valentina Giraldo


##  Sistema de Gestión de Citas Médicas — Comparador ABB vs Árbol Rojo-Negro

> **Proyecto educativo** para comprender en profundidad las diferencias entre un **Árbol Binario de Búsqueda (ABB)** sin balanceo y un **Árbol Rojo-Negro (ARN)** auto-balanceado, aplicado a un caso real: gestión de citas médicas con prioridad.

---

##  Objetivos educativos

-  Comprender la estructura y comportamiento de un **ABB sin balanceo**.
-  Implementar un **Árbol Rojo-Negro** con mantenimiento automático del balance (inserción + rotaciones).
-  **Comparar rendimiento** (tiempo, altura, eficiencia) con distintos patrones de datos.
-  Visualizar cómo los datos ordenados **degradan el ABB**, mientras el ARN se mantiene eficiente.
-  Aplicar el patrón **Modelo-Vista-Controlador (MVC)** en Python con interfaz gráfica.

---

##  Requisitos

- **Python 3.8+**
- Librerías estándar:
  - `tkinter` (interfaz gráfica)
  - `datetime`, `time`, `enum`

###  Instalación (solo si falta tkinter)

| Sistema | Comando |
|--------|---------|
| **Ubuntu/Debian** | `sudo apt install python3-tk` |
| **Fedora** | `sudo dnf install python3-tkinter` |
| **Windows** | Viene incluido si instalaste Python desde [python.org](https://python.org) (marca ✅ *tcl/tk*) |
| **macOS** | Generalmente incluido; si usas `pyenv`, instala con: `env PYTHON_CONFIGURE_OPTS='--enable-framework' pyenv install 3.11.9` |

---

##  Estructura del proyecto

clinica_arboles/
├── main.py # Punto de entrada
├── README.md # Este archivo
├── models/
│ ├── cita.py # Modelo de datos
│ ├── abb.py # Árbol Binario de Búsqueda (sin balanceo)
│ └── arn.py # Árbol Rojo-Negro (inserción + balanceo)
├── views/
│ └── app_view.py # Interfaz gráfica con tkinter
└── controllers/
└── clinica_controller.py # Lógica y comparación de rendimiento

##  Cómo ejecutar

1. Clona o descarga el proyecto.
2. Abre una terminal en la carpeta `clinica_arboles`.
3. Ejecuta:
   ```bash
   python main.py
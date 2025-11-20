# views/app_view.py
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from datetime import datetime

class AppView:
    """
    Vista: interfaz gráfica con tkinter.
    Sigue patrón MVC: solo muestra y captura entrada; delega lógica al controlador.
    """
    def __init__(self, root, controller):
        self.root = root
        self.controller = controller
        self.root.title("🏥 Gestión de Citas Médicas - Comparador ABB vs ARN")
        self.root.geometry("950x700")
        self.root.resizable(True, True)

        # Estilo moderno
        style = ttk.Style()
        style.theme_use("clam")  # Más agradable que 'default'

        self._crear_widgets()

    def _crear_widgets(self):
        # Notebook (pestañas)
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        # Pestaña 1: Inserción y operaciones básicas
        tab_operaciones = ttk.Frame(notebook)
        notebook.add(tab_operaciones, text="➕ Agregar / Buscar")

        # Pestaña 2: Comparación y pruebas
        tab_comparacion = ttk.Frame(notebook)
        notebook.add(tab_comparacion, text="📊 Comparar Rendimiento")

        # Pestaña 3: Visualización de árboles
        tab_arboles = ttk.Frame(notebook)
        notebook.add(tab_arboles, text="🌳 Ver Estructura")

        # === Pestaña 1: Operaciones ===
        self._crear_tab_operaciones(tab_operaciones)
        
        # === Pestaña 2: Comparación ===
        self._crear_tab_comparacion(tab_comparacion)
        
        # === Pestaña 3: Árboles ===
        self._crear_tab_arboles(tab_arboles)

    def _crear_tab_operaciones(self, parent):
        # Frame izquierdo: formulario
        frame_form = ttk.LabelFrame(parent, text="📥 Ingresar Nueva Cita", padding=10)
        frame_form.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

        # Etiquetas y entradas
        ttk.Label(frame_form, text="Nombre:").grid(row=0, column=0, sticky="w", pady=2)
        self.entry_nombre = ttk.Entry(frame_form, width=25)
        self.entry_nombre.grid(row=0, column=1, pady=2)
        self.entry_nombre.insert(0, "Ana García")

        ttk.Label(frame_form, text="Hora (HH:MM):").grid(row=1, column=0, sticky="w", pady=2)
        self.entry_hora = ttk.Entry(frame_form, width=10)
        self.entry_hora.grid(row=1, column=1, sticky="w", pady=2)
        self.entry_hora.insert(0, "10:30")

        ttk.Label(frame_form, text="Prioridad (1-5):").grid(row=2, column=0, sticky="w", pady=2)
        self.spinbox_prioridad = ttk.Spinbox(frame_form, from_=1, to=5, width=5)
        self.spinbox_prioridad.grid(row=2, column=1, sticky="w", pady=2)
        self.spinbox_prioridad.set(2)

        ttk.Label(frame_form, text="Motivo:").grid(row=3, column=0, sticky="w", pady=2)
        self.entry_motivo = ttk.Entry(frame_form, width=25)
        self.entry_motivo.grid(row=3, column=1, pady=2)
        self.entry_motivo.insert(0, "Control general")

        # Botón insertar
        btn_insertar = ttk.Button(frame_form, text="✅ Insertar en ABB y ARN", 
                                  command=self._on_insertar)
        btn_insertar.grid(row=4, column=0, columnspan=2, pady=10)

        # Frame derecho: resultados y búsquedas
        frame_acciones = ttk.LabelFrame(parent, text="🔍 Acciones Rápidas", padding=10)
        frame_acciones.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

        # Buscar por hora y prioridad
        ttk.Label(frame_acciones, text="Buscar cita exacta:").grid(row=0, column=0, columnspan=2, sticky="w")
        ttk.Label(frame_acciones, text="Hora:").grid(row=1, column=0, sticky="w")
        self.entry_buscar_hora = ttk.Entry(frame_acciones, width=8)
        self.entry_buscar_hora.grid(row=1, column=1, sticky="w")
        self.entry_buscar_hora.insert(0, "10:30")

        ttk.Label(frame_acciones, text="Prioridad:").grid(row=2, column=0, sticky="w")
        self.spinbox_buscar_prio = ttk.Spinbox(frame_acciones, from_=1, to=5, width=3)
        self.spinbox_buscar_prio.grid(row=2, column=1, sticky="w")
        self.spinbox_buscar_prio.set(2)

        btn_buscar = ttk.Button(frame_acciones, text="🔎 Buscar", command=self._on_buscar)
        btn_buscar.grid(row=3, column=0, columnspan=2, pady=5)

        # Buscar por rango
        ttk.Label(frame_acciones, text="Buscar en rango:").grid(row=4, column=0, columnspan=2, sticky="w", pady=(10,0))
        ttk.Label(frame_acciones, text="Desde:").grid(row=5, column=0, sticky="w")
        self.entry_rango_ini = ttk.Entry(frame_acciones, width=8)
        self.entry_rango_ini.grid(row=5, column=1, sticky="w")
        self.entry_rango_ini.insert(0, "09:00")

        ttk.Label(frame_acciones, text="Hasta:").grid(row=6, column=0, sticky="w")
        self.entry_rango_fin = ttk.Entry(frame_acciones, width=8)
        self.entry_rango_fin.grid(row=6, column=1, sticky="w")
        self.entry_rango_fin.insert(0, "12:00")

        btn_rango = ttk.Button(frame_acciones, text="📆 Buscar Rango", command=self._on_buscar_rango)
        btn_rango.grid(row=7, column=0, columnspan=2, pady=5)

        # Tabla de resultados
        frame_resultados = ttk.LabelFrame(parent, text="📋 Último Resultado", padding=10)
        frame_resultados.grid(row=1, column=0, columnspan=2, padx=10, pady=10, sticky="nsew")

        # Treeview para mostrar citas
        cols = ("ID", "Hora", "Nombre", "Prioridad", "Motivo")
        self.tree_resultados = ttk.Treeview(frame_resultados, columns=cols, show="headings", height=6)
        for col in cols:
            self.tree_resultados.heading(col, text=col)
            self.tree_resultados.column(col, width=100 if col=="Nombre" else 70)
        self.tree_resultados.pack(fill="both", expand=True)

        # Scrollbar para la tabla
        scrollbar = ttk.Scrollbar(frame_resultados, orient="vertical", command=self.tree_resultados.yview)
        self.tree_resultados.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        # Configurar expansión
        parent.columnconfigure(0, weight=1)
        parent.columnconfigure(1, weight=1)
        parent.rowconfigure(1, weight=1)

    def _crear_tab_comparacion(self, parent):
        frame = ttk.Frame(parent, padding=10)
        frame.pack(fill="both", expand=True)

        # Botones de prueba
        btn_limpiar = ttk.Button(frame, text="🧹 Limpiar Todos los Datos", 
                                command=self._on_limpiar)
        btn_limpiar.pack(pady=5)

        # Generar conjuntos de prueba
        frame_pruebas = ttk.LabelFrame(frame, text="🧪 Generar Datos de Prueba", padding=10)
        frame_pruebas.pack(fill="x", pady=10)

        self.var_tipo_prueba = tk.StringVar(value="ordenado")
        ttk.Radiobutton(frame_pruebas, text="Ordenado (peor caso ABB)", 
                        variable=self.var_tipo_prueba, value="ordenado").pack(anchor="w")
        ttk.Radiobutton(frame_pruebas, text="Aleatorio", 
                        variable=self.var_tipo_prueba, value="aleatorio").pack(anchor="w")
        ttk.Radiobutton(frame_pruebas, text="Inverso", 
                        variable=self.var_tipo_prueba, value="inverso").pack(anchor="w")

        ttk.Label(frame_pruebas, text="Cantidad:").pack(anchor="w", pady=(5,0))
        self.entry_cantidad = ttk.Entry(frame_pruebas, width=10)
        self.entry_cantidad.pack(anchor="w", pady=2)
        self.entry_cantidad.insert(0, "100")

        btn_generar = ttk.Button(frame_pruebas, text="🚀 Ejecutar Prueba", 
                                command=self._on_generar_prueba)
        btn_generar.pack(pady=10)

        # Área de resultados de comparación
        self.text_comparacion = scrolledtext.ScrolledText(frame, height=15, wrap=tk.WORD)
        self.text_comparacion.pack(fill="both", expand=True, pady=10)
        self.text_comparacion.insert(tk.END, "Los resultados de las pruebas aparecerán aquí...\n")

    def _crear_tab_arboles(self, parent):
        frame = ttk.Frame(parent, padding=10)
        frame.pack(fill="both", expand=True)

        # Botones para actualizar vistas
        frame_btns = ttk.Frame(frame)
        frame_btns.pack(fill="x", pady=(0,10))

        btn_ver_abb = ttk.Button(frame_btns, text="👁️ Ver Árbol ABB", command=self._on_ver_abb)
        btn_ver_abb.pack(side="left", padx=5)

        btn_ver_arn = ttk.Button(frame_btns, text="👁️ Ver Árbol ARN", command=self._on_ver_arn)
        btn_ver_arn.pack(side="left", padx=5)

        # Área de texto para mostrar árboles
        self.text_arboles = scrolledtext.ScrolledText(frame, height=25, wrap=tk.NONE, font=("Courier", 10))
        self.text_arboles.pack(fill="both", expand=True)

        # Información de altura actual
        self.label_alturas = ttk.Label(frame, text="Altura ABB: ? | Altura ARN: ?", 
                                      font=("TkDefaultFont", 10, "bold"))
        self.label_alturas.pack(pady=(5,0))

        # Actualizar alturas al inicio
        self._actualizar_alturas()

    # ====== MANEJADORES DE EVENTOS ======
    def _on_insertar(self):
        nombre = self.entry_nombre.get().strip()
        hora = self.entry_hora.get().strip()
        prioridad = int(self.spinbox_prioridad.get())
        motivo = self.entry_motivo.get().strip()

        if not nombre or not hora:
            messagebox.showwarning("⚠️ Advertencia", "Nombre y hora son obligatorios.")
            return

        resultado = self.controller.insertar_cita(nombre, hora, prioridad, motivo)

        if "error" in resultado:
            messagebox.showerror("❌ Error", resultado["error"])
            return

        # Mostrar resultado
        cita = resultado["cita"]
        self._mostrar_en_tabla([cita])
        self._mostrar_mensaje(f"✅ Cita insertada:\n{cita}\n\nTiempo ABB: {resultado['tiempos']['abb']} ms\nTiempo ARN: {resultado['tiempos']['arn']} ms\nAltura ABB: {resultado['alturas']['abb']} | ARN: {resultado['alturas']['arn']}")

        # Actualizar alturas en pestaña 3
        self._actualizar_alturas()

    def _on_buscar(self):
        hora = self.entry_buscar_hora.get().strip()
        prioridad = int(self.spinbox_buscar_prio.get())
        resultado = self.controller.buscar_cita(hora, prioridad)

        abb = resultado["abb"]
        arn = resultado["arn"]

        mensaje = f"🔍 Búsqueda de cita {hora} (P{prioridad}):\n"
        mensaje += f"ABB: {'Encontrada' if abb['cita'] else 'No encontrada'} ({abb['tiempo_ms']} ms)\n"
        mensaje += f"ARN: {'Encontrada' if arn['cita'] else 'No encontrada'} ({arn['tiempo_ms']} ms)\n"
        mensaje += f"¿Coinciden? {'✅ Sí' if resultado['coinciden'] else '❌ No'}"

        self._mostrar_en_tabla([abb['cita']] if abb['cita'] else [])
        self._mostrar_mensaje(mensaje)

    def _on_buscar_rango(self):
        ini = self.entry_rango_ini.get().strip()
        fin = self.entry_rango_fin.get().strip()
        resultado = self.controller.buscar_rango(ini, fin)

        abb = resultado["abb"]
        arn = resultado["arn"]

        mensaje = f"📆 Citas entre {ini} y {fin}:\n"
        mensaje += f"ABB: {abb['cantidad']} citas ({abb['tiempo_ms']} ms)\n"
        mensaje += f"ARN: {arn['cantidad']} citas ({arn['tiempo_ms']} ms)\n"
        mensaje += f"¿Coinciden? {'✅ Sí' if resultado['coinciden'] else '❌ No'}"

        # Mostrar las citas del ARN (más confiable por balanceo)
        self._mostrar_en_tabla(arn["citas"])
        self._mostrar_mensaje(mensaje)

    def _on_limpiar(self):
        self.controller.limpiar_datos()
        self._limpiar_tabla()
        self._mostrar_mensaje("🧹 Todos los datos han sido eliminados.")
        self._actualizar_alturas()

    def _on_generar_prueba(self):
        try:
            n = int(self.entry_cantidad.get())
            if n < 1:
                raise ValueError
        except:
            messagebox.showerror("❌ Error", "Cantidad debe ser un número entero positivo.")
            return

        tipo = self.var_tipo_prueba.get()
        resultado = self.controller.generar_datos_prueba(n, tipo)

        # Mostrar en área de comparación
        texto = f"🧪 Prueba completada: {resultado['cantidad']} citas ({resultado['tipo']})\n"
        texto += "="*50 + "\n"
        texto += f"⏱️  Tiempo inserción ABB: {resultado['tiempos_ms']['abb']} ms\n"
        texto += f"⏱️  Tiempo inserción ARN: {resultado['tiempos_ms']['arn']} ms\n"
        texto += f"📈 Altura ABB: {resultado['alturas']['abb']}\n"
        texto += f"📈 Altura ARN: {resultado['alturas']['arn']}\n"
        texto += f"💡 Razón altura (ABB/ARN): {resultado['alturas']['abb'] / resultado['alturas']['arn']:.1f}x\n"
        texto += f"🎯 Eficiencia ARN: {'✅ Alta' if resultado['alturas']['arn'] < 2 * (resultado['cantidad']).bit_length() else '⚠️ Verificar'}\n"
        texto += "\n" + "="*50 + "\n"

        self.text_comparacion.delete(1.0, tk.END)
        self.text_comparacion.insert(tk.END, texto)
        self._actualizar_alturas()

    def _on_ver_abb(self):
        arbol_str = self.controller.abb.imprimir_arbol()
        self.text_arboles.delete(1.0, tk.END)
        self.text_arboles.insert(tk.END, "=== ÁRBOL BINARIO (ABB) ===\n" + arbol_str)

    def _on_ver_arn(self):
        arbol_str = self.controller.arn.imprimir_arbol()
        self.text_arboles.delete(1.0, tk.END)
        self.text_arboles.insert(tk.END, "=== ÁRBOL ROJO-NEGRO (ARN) ===\n" + arbol_str)

    # ====== FUNCIONES AUXILIARES ======
    def _mostrar_en_tabla(self, citas):
        """Limpia y muestra una lista de citas en la tabla"""
        for item in self.tree_resultados.get_children():
            self.tree_resultados.delete(item)
        for cita in citas:
            self.tree_resultados.insert("", "end", values=(
                cita.id,
                cita.hora.strftime("%H:%M"),
                cita.nombre,
                f"P{cita.prioridad}",
                cita.motivo[:30]  # Truncar motivo largo
            ))

    def _limpiar_tabla(self):
        for item in self.tree_resultados.get_children():
            self.tree_resultados.delete(item)

    def _mostrar_mensaje(self, mensaje):
        """Muestra mensaje en el área de comparación (útil para logs cortos)"""
        self.text_comparacion.insert(tk.END, "\n" + mensaje + "\n")
        self.text_comparacion.see(tk.END)  # Auto-scroll

    def _actualizar_alturas(self):
        alturas = self.controller.obtener_alturas()
        texto = f"Altura ABB: {alturas['abb']} | Altura ARN: {alturas['arn']}"
        self.label_alturas.config(text=texto)
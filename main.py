# main.py (versión diagnóstico)
import sys
import traceback
import tkinter as tk

def verificar_tkinter():
    try:
        import tkinter as tk
        root = tk.Tk()
        root.title(" Prueba de tkinter")
        tk.Label(root, text="¡tkinter funciona correctamente!", font=("Arial", 14), fg="green").pack(padx=20, pady=20)
        root.after(3000, root.destroy)  # Cierra en 3 segundos
        root.mainloop()
        print(" tkinter está funcionando.")
        return True
    except Exception as e:
        print(f" Error con tkinter: {e}")
        traceback.print_exc()
        return False

def main():
    print("="*50)
    print(" DIAGNÓSTICO: Gestión de Citas Médicas - ABB vs ARN")
    print("="*50)
    
    # Paso 1: Verificar Python y sistema
    print(f"🐍 Python: {sys.version}")
    print(f"💻 Plataforma: {sys.platform}")
    
    # Paso 2: Verificar tkinter
    print("\n[1/3] Verificando tkinter...")
    if not verificar_tkinter():
        print("\n FALLÓ: No se puede abrir ventana gráfica.")
        print("   → En Ubuntu/Debian: ejecute `sudo apt install python3-tk`")
        print("   → En Windows: reinstale Python desde python.org (marque 'tcl/tk')")
        print("   → En macOS con pyenv: `env PYTHON_CONFIGURE_OPTS='--enable-framework' pyenv install 3.11.9`")
        return

    # Paso 3: Importar controlador y vista (con captura de errores)
    print("\n[2/3] Cargando módulos...")
    try:
        from controllers.clinica_controller import ClinicaController
        from views.app_view import AppView
        print("    Controlador y vista importados.")
    except Exception as e:
        print(f"    Error al importar: {e}")
        traceback.print_exc()
        return

    # Paso 4: Iniciar app
    print("\n[3/3] Iniciando interfaz gráfica...")
    try:
        controller = ClinicaController()
        root = tk.Tk()
        app = AppView(root, controller)
        print("    ¡Interfaz creada! Ejecutando mainloop...")
        root.mainloop()
        print(" Aplicación cerrada normalmente.")
    except Exception as e:
        print(f"    Error al iniciar la app: {e}")
        traceback.print_exc()

if __name__ == "__main__":
    main()
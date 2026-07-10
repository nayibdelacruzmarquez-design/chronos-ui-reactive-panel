import sys
import asyncio
from PySide6.QtWidgets import QApplication
from qasync import QEventLoop
from views.main_window import MainWindow


def main():
    """Punto de entrada principal de la aplicación Chronos-UI."""
    app = QApplication(sys.argv)

    # Inicialización e inyección del bucle de eventos de qasync en el entorno de Qt
    event_loop = QEventLoop(app)
    asyncio.set_event_loop(event_loop)

    # Instanciación de la vista principal de la interfaz de usuario
    window = MainWindow()
    window.show()

    # Ejecución del bucle unificado de eventos asíncronos
    with event_loop:
        event_loop.run_forever()


if __name__ == "__main__":
    main()
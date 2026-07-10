import asyncio
from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QFrame
from PySide6.QtCore import Qt
from qasync import asyncSlot
from services.data_service import DataService
from core.ui_manager import UIManager


class MainWindow(QMainWindow):
    """Ventana principal que gestiona el layout de la interfaz y la suscripción a eventos de red."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Chronos-UI | Arquitectura Reactiva Python")
        self.setMinimumSize(450, 350)

        # Inicialización de dependencias del núcleo y de negocio
        self.service = DataService()
        self.ui_manager = UIManager()
        self.current_task: asyncio.Task = None

        # Configuración visual y enlace de componentes
        self.init_ui()
        self.apply_dark_styles()
        self.connect_signals()

    def init_ui(self):
        """Inicializa los componentes visuales de la interfaz gráfica."""
        main_layout = QVBoxLayout()
        main_layout.setSpacing(15)

        lbl_title = QLabel("FinTech Aura | Panel de Monitoreo")
        lbl_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lbl_title.setStyleSheet("font-size: 16px; font-weight: bold; color: #E2E8F0;")
        main_layout.addWidget(lbl_title)

        # Contenedor tipo Tarjeta para el despliegue de métricas financieras
        card_frame = QFrame()
        card_frame.setObjectName("CardFrame")
        card_layout = QVBoxLayout(card_frame)

        self.lbl_btc = QLabel("BTC: --.-- USD")
        self.lbl_eth = QLabel("ETH: --.-- USD")
        self.lbl_sol = QLabel("SOL: --.-- USD")

        for lbl in [self.lbl_btc, self.lbl_eth, self.lbl_sol]:
            lbl.setStyleSheet("font-size: 14px; font-family: monospace; color: #CBD5E1;")
            card_layout.addWidget(lbl)

        main_layout.addWidget(card_frame)

        # Indicador de ejecución de tareas concurrentes
        self.lbl_spinner = QLabel("[ Loop en Espera ]")
        self.lbl_spinner.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_spinner.setStyleSheet("color: #64748B; font-weight: bold; font-family: monospace;")
        main_layout.addWidget(self.lbl_spinner)

        # Barra de estado inferior para feedback de excepciones o éxito
        self.lbl_status = QLabel("Estado: Listo")
        self.lbl_status.setWordWrap(True)
        main_layout.addWidget(self.lbl_status)

        # Sección inferior de control de acciones del usuario
        btn_layout = QHBoxLayout()
        self.btn_fetch = QPushButton("Actualizar API")
        self.btn_cancel = QPushButton("Cancelar")
        self.btn_cancel.setEnabled(False)

        btn_layout.addWidget(self.btn_fetch)
        btn_layout.addWidget(self.btn_cancel)
        main_layout.addLayout(btn_layout)

        container = QWidget()
        container.setLayout(main_layout)
        self.setCentralWidget(container)

    def apply_dark_styles(self):
        """Aplica la hoja de estilos CSS/QSS personalizada alineada con principios modernos de accesibilidad."""
        self.setStyleSheet("""
            QMainWindow { background-color: #0F172A; }
            #CardFrame { background-color: #1E293B; border: 1px solid #334155; border-radius: 8px; padding: 10px; }
            QPushButton { background-color: #2563EB; color: white; border: none; padding: 8px 16px; font-weight: bold; border-radius: 4px; font-size: 12px; }
            QPushButton:hover { background-color: #1D4ED8; }
            QPushButton:disabled { background-color: #334155; color: #64748B; }
            QPushButton#btn_cancel { background-color: #DC2626; }
            QPushButton#btn_cancel:hover { background-color: #B91C1C; }
        """)
        self.btn_cancel.setObjectName("btn_cancel")

    def connect_signals(self):
        """Conecta las interacciones del hardware y señales internas del núcleo hacia los slots reactivos."""
        self.btn_fetch.clicked.connect(self.on_fetch_clicked)
        self.btn_cancel.clicked.connect(self.on_cancel_clicked)

        # Enlace de señales asíncronas seguras desde el UIManager
        self.ui_manager.prices_updated.connect(self.update_prices_ui)
        self.ui_manager.status_message.connect(self.update_status_bar)
        self.ui_manager.loading_state.connect(self.toggle_loading_views)

    @asyncSlot()
    async def on_fetch_clicked(self):
        """Controlador asíncrono para gestionar el flujo de actualización de la API de forma concurrente."""
        # Estrategia de control de concurrencia: Cancelación previa activa ante solicitudes repetitivas
        if self.current_task and not self.current_task.done():
            self.current_task.cancel()
            self.ui_manager.status_message.emit("Petición previa cancelada.", False)

        # Activación del estado visual de carga
        self.ui_manager.loading_state.emit(True)
        self.current_task = asyncio.create_task(self.service.fetch_crypto_prices())

        try:
            data = await self.current_task
            self.ui_manager.prices_updated.emit(data)
            self.ui_manager.status_message.emit("Sincronización exitosa con FinTech Aura API.", False)
        except asyncio.CancelledError:
            self.ui_manager.status_message.emit("Operación cancelada.", False)
        except ConnectionError as e:
            self.ui_manager.status_message.emit(str(e), True)
        finally:
            self.ui_manager.loading_state.emit(False)

    def on_cancel_clicked(self):
        """Interrumpe explícitamente el hilo de ejecución asíncrono si se encuentra activo."""
        if self.current_task and not self.current_task.done():
            self.current_task.cancel()

    def update_prices_ui(self, data: dict):
        """Actualiza las etiquetas de precios en la UI tras la recepción exitosa de la señal de datos."""
        self.lbl_btc.setText(f"BTC: {data['BTC']:,} USD")
        self.lbl_eth.setText(f"ETH: {data['ETH']:,} USD")
        self.lbl_sol.setText(f"SOL: {data['SOL']:,} USD")

    def toggle_loading_views(self, is_loading: bool):
        """Altera el estado y visualización de los componentes reactivos durante operaciones de red."""
        if is_loading:
            self.lbl_spinner.setText("[ 🔄 CONSULTANDO API ASÍNCRONA... ]")
            self.lbl_spinner.setStyleSheet("color: #38BDF8; font-weight: bold; font-family: monospace;")
            self.btn_cancel.setEnabled(True)
        else:
            self.lbl_spinner.setText("[ Loop en Espera ]")
            self.lbl_spinner.setStyleSheet("color: #64748B; font-weight: bold; font-family: monospace;")
            self.btn_cancel.setEnabled(False)

    def update_status_bar(self, message: str, is_error: bool):
        """Maneja el ruteo de información de feedback en la barra inferior aplicando colores semánticos estandarizados."""
        text_color = "#F87171" if is_error else "#4ADE80"
        self.lbl_status.setText(f"Estado: {message}")
        self.lbl_status.setStyleSheet(f"color: {text_color}; font-weight: bold; font-size: 11px;")
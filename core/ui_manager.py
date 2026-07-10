from PySide6.QtCore import QObject, Signal


class UIManager(QObject):
    """
    Gestor centralizado de estado y eventos asíncronos para la interfaz gráfica.
    Implementa el patrón Observer mediante señales seguras de PySide6 para evitar
    problemas de concurrencia en el hilo principal de renderizado (Thread-Safety).
    """
    # Señal para transportar diccionarios con datos de cotizaciones extraídas
    prices_updated = Signal(dict)

    # Señal para manejar el estado de las alertas e información de la barra de estado
    # Recibe: (str: mensaje, bool: indicador_de_error)
    status_message = Signal(str, bool)

    # Señal booleana para conmutar los estados de carga (Spinners, deshabilitar inputs)
    loading_state = Signal(bool)
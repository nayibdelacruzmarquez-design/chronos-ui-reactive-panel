# Chronos-UI | Arquitectura Reactiva Asincrónica

Este proyecto implementa una solución de interfaz gráfica de alta disponibilidad y reactividad para el panel de monitoreo financiero de **FinTech Aura**. La arquitectura resuelve de forma nativa los problemas de congelamiento de la interfaz de usuario (*UI-blocking*) mediante la integración de un bucle de eventos unificado entre el toolkit gráfico y la librería de concurrencia cooperativa de Python.

---

## Requisitos e Instalación

El entorno de ejecución ha sido estandarizado y fijado para evitar conflictos de dependencias o fallos en la carga de librerías dinámicas (DLLs) en sistemas operativos Windows.

### Prerrequisitos
* **Python**: Versión 3.10 o superior (Recomendado de 64 bits).
* **Entorno Virtual**: Se sugiere el uso de `venv` o `conda` para el aislamiento de paquetes.

### Pasos para la Instalación

1. **Clonar o estructurar el repositorio** en su directorio local.
2. **Activar el entorno virtual** de su preferencia. En Windows (PyCharm Terminal):
   ```bash
   .venv\Scripts\activate
   ```
### Instalar dependencias
   ```bash
   pip install -r requirements.txt
   ```
### Ejecución del proyecto
   ```bash
   python main.py
   ```
## Pruebas de estrés e interacción
1. Actualización Asíncrona: Al presionar "Actualizar API", el hilo principal cede el control de forma cooperativa durante la latencia simulada de red, manteniendo la UI responsiva a 60 FPS.
2. Mitigación de Tormenta de Clics: Si se presiona el botón repetidamente, el sistema intercepta la tarea activa de asyncio.Task y ejecuta una rutina `task.cancel()` controlada antes de instanciar la nueva petición, evitando fugas de memoria.
3. Cancelación Manual: El botón "Cancelar" interrumpe de forma segura e inmediata cualquier corrutina en segundo plano en ejecución.

## Estructura del proyecto 
```mermaid
Chronos-UI/
│
├── core/
│   ├── __init__.py
│   └── ui_manager.py       # Gestor central de estado y definición de señales (Signals thread-safe).
│
├── services/
│   ├── __init__.py
│   └── data_service.py     # Lógica de negocio y corrutinas asíncronas de E/S (I/O-Bound).
│
├── views/
│   ├── __init__.py
│   └── main_window.py      # Componentes visuales, estilos (QSS) y slots asíncronos (@asyncSlot).
│
├── main.py                 # Orquestador del ciclo de vida e inyección de QEventLoop con qasync.
├── requirements.txt        # Manifiesto de dependencias con versiones fijadas.
└── README.md               # Documentación técnica del sistema.
```

## Detalles de diseño e integración
1. Motor Gráfico: PySide6 (Suite oficial de Qt para Python), seleccionado por su óptima estabilidad en entornos Windows.
2. Patrón de Integración: Uso de qasync para inyectar las capacidades del bucle de asyncio directo dentro del QEventLoop de Qt, ejecutando todo sobre un solo hilo de ejecución y eliminando las condiciones de carrera concurrentes.
3. Comunicación Segura: Desacoplamiento estricto a través del patrón de Señales y Slots para la actualización de elementos visuales en un entorno thread-safe.

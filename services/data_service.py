import asyncio
import random


class DataService:
    """Servicio encargado de la lógica de negocio y las peticiones de datos de forma asíncrona."""

    async def fetch_crypto_prices(self) -> dict:
        """
        Simula una petición asíncrona E/S (I/O-Bound) a la API externa de FinTech Aura.
        Utiliza suspensión voluntaria mediante asyncio para evitar bloquear el ciclo gráfico.
        """
        # Simulación de latencia de red mediante suspensión no bloqueante del hilo
        await asyncio.sleep(1.8)

        # Generación de datos simulados con ligeras fluctuaciones de mercado
        return {
            "BTC": random.randint(64000, 65500),
            "ETH": random.randint(3400, 3550),
            "SOL": random.randint(140, 155)
        }
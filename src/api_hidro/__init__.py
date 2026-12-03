from api_hidro.api_requests.hidro_inventario import (
    inventario_completo,
    inventario_por_codigo_estacao,
    retorna_inventario,
    retorna_inventario_completo,
)
from api_hidro.api_requests.hidro_serie import (
    serie_historica_chuva,
    serie_historica_cota,
    serie_historica_vazao,
)
from api_hidro.api_requests.hidro_telemetrica import (
    serie_historica_telemetrica_adotada,
    serie_historica_telemetrica_detalhada,
)

__all__ = [
    "inventario_completo",
    "inventario_por_codigo_estacao",
    "retorna_inventario",
    "retorna_inventario_completo",
    "serie_historica_chuva",
    "serie_historica_cota",
    "serie_historica_telemetrica_adotada",
    "serie_historica_telemetrica_detalhada",
    "serie_historica_vazao",
]

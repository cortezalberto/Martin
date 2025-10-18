"""
Constantes centralizadas del sistema de gestión forestal.

Este módulo centraliza todas las constantes del sistema siguiendo
la convención UPPER_CASE de Python.
"""

# ============================================
# CONSTANTES DE AGUA
# ============================================

# Cantidad mínima de agua (en litros) requerida para realizar riego
AGUA_MINIMA = 10

# Agua inicial por defecto en una plantación (en litros)
AGUA_INICIAL_PLANTACION = 500


# ============================================
# CONSTANTES DE RIEGO AUTOMATIZADO
# ============================================

# Temperatura mínima para activar riego (en °C)
TEMP_MIN_RIEGO = 8

# Temperatura máxima para activar riego (en °C)
TEMP_MAX_RIEGO = 15

# Humedad máxima para activar riego (en %)
HUMEDAD_MAX_RIEGO = 50

# Intervalo de lectura de sensor de temperatura (en segundos)
INTERVALO_SENSOR_TEMPERATURA = 2.0

# Intervalo de lectura de sensor de humedad (en segundos)
INTERVALO_SENSOR_HUMEDAD = 3.0

# Intervalo de control de riego (en segundos)
INTERVALO_CONTROL_RIEGO = 2.5

# Timeout para detener threads de forma segura (en segundos)
THREAD_JOIN_TIMEOUT = 2.0


# ============================================
# CONSTANTES DE SENSORES
# ============================================

# Rango de temperatura del sensor (en °C)
SENSOR_TEMP_MIN = -25
SENSOR_TEMP_MAX = 50

# Rango de humedad del sensor (en %)
SENSOR_HUMEDAD_MIN = 0
SENSOR_HUMEDAD_MAX = 100


# ============================================
# CONSTANTES DE PERSISTENCIA
# ============================================

# Directorio donde se guardan los archivos de datos
DIRECTORIO_DATA = "data"

# Extensión de archivos de datos
EXTENSION_DATA = ".dat"


# ============================================
# CONSTANTES DE CULTIVOS
# ============================================

# Superficies por tipo de cultivo (en m²)
SUPERFICIE_PINO = 2.0
SUPERFICIE_OLIVO = 3.0
SUPERFICIE_LECHUGA = 0.10
SUPERFICIE_ZANAHORIA = 0.15

# Agua inicial por tipo de cultivo (en litros)
AGUA_INICIAL_PINO = 2
AGUA_INICIAL_OLIVO = 5
AGUA_INICIAL_LECHUGA = 1
AGUA_INICIAL_ZANAHORIA = 0

# Absorción de agua por riego (en litros)
ABSORCION_PINO = 3
ABSORCION_OLIVO = 4
ABSORCION_LECHUGA = 2
ABSORCION_ZANAHORIA = 1


# ============================================
# CONSTANTES DE ARBOLES
# ============================================

# Altura inicial de árboles (en metros)
ALTURA_INICIAL_ARBOL = 1.0

# Incremento de altura por riego (en metros)
INCREMENTO_ALTURA_RIEGO = 0.1


# ============================================
# CONSTANTES DE ESTRATEGIAS DE ABSORCIÓN
# ============================================

# Absorción seasonal - Primavera/Verano (meses 3-8) en litros
ABSORCION_SEASONAL_VERANO = 5

# Absorción seasonal - Otoño/Invierno (meses 9-12, 1-2) en litros
ABSORCION_SEASONAL_INVIERNO = 2

# Mes de inicio de temporada de verano (marzo)
MES_INICIO_VERANO = 3

# Mes de fin de temporada de verano (agosto)
MES_FIN_VERANO = 8

# Absorción constante por defecto para hortalizas (en litros)
ABSORCION_CONSTANTE_DEFAULT = 2


# ============================================
# CONSTANTES DE TEMPORADAS Y FLORACIÓN
# ============================================

# Meses de floración del pino (septiembre a diciembre)
MES_INICIO_FLORACION_PINO = 9
MES_FIN_FLORACION_PINO = 12

# Meses de floración del olivo (septiembre a diciembre)
MES_INICIO_FLORACION_OLIVO = 9
MES_FIN_FLORACION_OLIVO = 12

# Meses de cosecha del olivo (mayo a julio)
MES_INICIO_COSECHA_OLIVO = 5
MES_FIN_COSECHA_OLIVO = 7

# Meses de crecimiento activo para árboles (otoño-invierno-primavera)
MESES_CRECIMIENTO_ACTIVO = [1, 2, 3, 4, 9, 10, 11, 12]

# Meses de bajo crecimiento para árboles (verano)
MESES_BAJO_CRECIMIENTO = [5, 6, 7, 8]


# ============================================
# CONSTANTES DE CONSUMO DE AGUA POR TEMPORADA
# ============================================

# Consumo de agua en temporada de crecimiento activo (litros)
CONSUMO_AGUA_CRECIMIENTO_ACTIVO = 2

# Consumo de agua en temporada de bajo crecimiento (litros)
CONSUMO_AGUA_BAJO_CRECIMIENTO = 1

# Consumo de agua constante para hortalizas (litros)
CONSUMO_AGUA_HORTALIZA = 1


# ============================================
# CONSTANTES DE CRECIMIENTO
# ============================================

# Incremento de altura por riego en temporada de crecimiento (metros)
INCREMENTO_ALTURA_PINO = 0.10
INCREMENTO_ALTURA_OLIVO = 0.01


# ============================================
# CONSTANTES DE CONTEXTO AMBIENTAL (para Strategy)
# ============================================

# Valores por defecto cuando no hay sensores disponibles
TEMPERATURA_DEFAULT = 20.0  # °C
HUMEDAD_DEFAULT = 50.0  # %
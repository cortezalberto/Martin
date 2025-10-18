"""
===============================================================================
SISTEMA DE GESTION FORESTAL - PATRONES DE DISENO
===============================================================================

Aplicacion de gestion forestal que demuestra el uso de multiples patrones de diseno:

PATRONES IMPLEMENTADOS:
1. SINGLETON - CultivoServiceRegistry (unica instancia del registro de servicios)
2. FACTORY METHOD - Creacion de cultivos segun tipo
3. OBSERVER - Sistema de monitoreo de sensores y eventos
4. STRATEGY - Algoritmos intercambiables de absorcion de agua

Ejecutar desde el directorio fORESTACION/:
    python -m python_forestacion.main
"""

import sys
import time
from datetime import date

# Constantes
from python_forestacion.constantes import THREAD_JOIN_TIMEOUT

# Entidades
from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.cultivos.olivo import Olivo
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.entidades.cultivos.zanahoria import Zanahoria
from python_forestacion.entidades.cultivos.cultivo import Cultivo
from python_forestacion.entidades.personal.herramienta import Herramienta
from python_forestacion.entidades.personal.tarea import Tarea
from python_forestacion.entidades.personal.trabajador import Trabajador
from python_forestacion.entidades.terrenos.tierra import Tierra
from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal

# Servicios
from python_forestacion.servicios.terrenos.tierra_service import TierraService
from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService
from python_forestacion.servicios.terrenos.registro_forestal_service import RegistroForestalService
from python_forestacion.servicios.personal.trabajador_service import TrabajadorService
from python_forestacion.servicios.negocio.fincas_service import FincasService
from python_forestacion.servicios.negocio.paquete import Paquete

# Sistema de riego
from python_forestacion.riego.sensores.temperatura_reader_task import TemperaturaReaderTask
from python_forestacion.riego.sensores.humedad_reader_task import HumedadReaderTask
from python_forestacion.riego.control.control_riego_task import ControlRiegoTask

# Excepciones
from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.superficie_insuficiente_exception import SuperficieInsuficienteException
from python_forestacion.excepciones.agua_agotada_exception import AguaAgotadaException
from python_forestacion.excepciones.persistencia_exception import PersistenciaException


def imprimir_encabezado():
    """Imprime el encabezado del sistema."""
    print("\n")
    print("=" * 70)
    print("         SISTEMA DE GESTION FORESTAL - PATRONES DE DISENO        ")
    print("=" * 70)
    print()


def imprimir_seccion(titulo):
    """Imprime un titulo de seccion."""
    print("-" * 70)
    print(f"  {titulo}")
    print("-" * 70)


def imprimir_patron(numero, nombre, descripcion):
    """Imprime informacion sobre un patron de diseno."""
    print("\n" + "=" * 70)
    print(f"PATRON {numero}: {nombre}")
    print("=" * 70)
    print(descripcion)
    print("=" * 70 + "\n")


def main():
    """Funcion principal que ejecuta todo el sistema."""
    try:
        imprimir_encabezado()

        # ===================================================================
        # PATRON 1: SINGLETON
        # ===================================================================
        # Los servicios obtienen automaticamente la UNICA INSTANCIA del
        # CultivoServiceRegistry usando el patron Singleton.
        # Esto garantiza que todos los servicios compartan el mismo registro.
        # ===================================================================

        imprimir_seccion("PATRON SINGLETON: Inicializando servicios")

        tierra_service = TierraService()
        plantacion_service = PlantacionService()
        registro_service = RegistroForestalService()
        trabajador_service = TrabajadorService()
        fincas_service = FincasService()

        print("[OK] Todos los servicios comparten la misma instancia del Registry\n")

        # ============================================
        # 1. CREAR TIERRA Y PLANTACION (usando servicio)
        # ============================================
        print("1. Creando tierra con plantacion...")

        terreno = tierra_service.crear_tierra_con_plantacion(
            id_padron_catastral=1,
            superficie=10000.0,  # m2
            domicilio="Agrelo, Mendoza",
            nombre_plantacion="Finca del Madero"
        )
        plantacion = terreno.get_finca()

        # ============================================
        # 2. CREAR REGISTRO FORESTAL
        # ============================================
        print("\n2. Creando registro forestal...")
        registro = RegistroForestal(
            id_padron=1,
            tierra=terreno,
            plantacion=plantacion,
            propietario="Juan Perez",
            avaluo=50309233.55
        )

        # ===================================================================
        # PATRON 2: FACTORY METHOD
        # ===================================================================
        # El metodo plantar() usa internamente un Factory Method para crear
        # instancias de diferentes tipos de cultivos (Pino, Olivo, Lechuga, etc.)
        # sin que el codigo cliente necesite conocer los detalles de construccion.
        # ===================================================================

        imprimir_seccion("PATRON FACTORY: Plantando cultivos")

        plantacion_service.plantar(plantacion, "Pino", 5)
        plantacion_service.plantar(plantacion, "Olivo", 5)
        plantacion_service.plantar(plantacion, "Lechuga", 5)
        plantacion_service.plantar(plantacion, "Zanahoria", 5)

        print("[OK] Cultivos creados mediante Factory Method\n")

        # ===================================================================
        # PATRON 3: OBSERVER
        # ===================================================================
        # Los sensores (temperatura y humedad) actuan como Observables que
        # emiten eventos. Los observadores registrados reciben notificaciones
        # automaticamente cuando cambian las lecturas de los sensores.
        # ===================================================================

        imprimir_seccion("PATRON OBSERVER: Sistema de sensores y riego")

        tarea_temp = TemperaturaReaderTask()
        tarea_hum = HumedadReaderTask()
        tarea_control = ControlRiegoTask(tarea_temp, tarea_hum, plantacion, plantacion_service)

        print("[INFO] Iniciando observadores de sensores...")

        # Iniciar threads daemon
        tarea_temp.start()
        tarea_hum.start()
        tarea_control.start()

        print("[OK] Sistema Observer activado - Los sensores notificaran cambios\n")

        # ============================================
        # 5. GESTION DE TRABAJADORES (usando servicio)
        # ============================================
        print("\n5. Gestionando trabajadores...")

        tareas = [
            Tarea(1, date.today(), "Desmalezar"),
            Tarea(2, date.today(), "Abonar"),
            Tarea(3, date.today(), "Marcar surcos")
        ]

        trabajadores = [
            Trabajador(43888734, "Juan Perez", tareas.copy()),
            Trabajador(40222333, "Maria Lopez", tareas.copy())
        ]

        plantacion.set_trabajadores(trabajadores)

        # Asignar apto medico explicitamente (usando servicio)
        print("\n5.1. Asignando apto medico a trabajadores...")
        trabajador_service.asignar_apto_medico(
            trabajadores[0],
            True,
            date.today(),
            "Estado de salud: excelente"
        )

        # Trabajador ejecuta tareas (usando servicio)
        print("\n5.2. Ejecutando tareas del trabajador...")
        trabajador_service.trabajar(
            trabajadores[0],
            date.today(),
            Herramienta(1, "Pala", True)
        )

        # ===================================================================
        # PATRON 4: STRATEGY
        # ===================================================================
        # Durante el riego, cada cultivo usa diferentes ESTRATEGIAS de absorcion
        # de agua segun su tipo (seasonal para arboles, constante para hortalizas).
        # Las estrategias son intercambiables y se pueden cambiar en tiempo de
        # ejecucion sin modificar el codigo de los cultivos.
        # ===================================================================

        imprimir_seccion("PATRON STRATEGY: Estrategias de absorcion de agua")
        print("[INFO] Los cultivos usan diferentes estrategias:")
        print("   - Arboles (Pino, Olivo): Absorcion Seasonal (varia por estacion)")
        print("   - Hortalizas (Lechuga, Zanahoria): Absorcion Constante")
        print("[OK] Estrategias intercambiables sin modificar codigo de cultivos\n")

        # ============================================
        # 6. SERVICIOS DE FINCAS (usando servicio)
        # ============================================
        print("6. Usando servicios de fincas...")
        fincas_service.add_finca(registro)

        # Fumigar
        fincas_service.fumigar(1, "insecto organico")

        # Cosechar y empaquetar (tipo-seguro)
        print("\n7. Cosechando cultivos...")
        caja1 = fincas_service.cosechar_yempaquetar(Lechuga)
        caja1.mostrar_contenido_caja()

        caja2 = fincas_service.cosechar_yempaquetar(Pino)
        caja2.mostrar_contenido_caja()

        # ============================================
        # 8. PERSISTENCIA (usando servicio)
        # ============================================
        print("\n8. Persistiendo registro...")
        registro_service.persistir(registro)

        # Leer registro
        print("\n9. Leyendo registro persistido...")
        registro_leido = RegistroForestalService.leer_registro("Juan Perez")
        registro_service.mostrar_datos(registro_leido)

        # ============================================
        # 10. DETENER SISTEMA DE RIEGO
        # ============================================
        print("\n10. Dejando correr sistema de riego por 20 segundos...")
        time.sleep(20)

        print("\n11. Deteniendo sistema de riego...")
        tarea_temp.detener()
        tarea_hum.detener()
        tarea_control.detener()

        # Esperar a que terminen los threads usando constante de timeout
        tarea_temp.join(timeout=THREAD_JOIN_TIMEOUT)
        tarea_hum.join(timeout=THREAD_JOIN_TIMEOUT)
        tarea_control.join(timeout=THREAD_JOIN_TIMEOUT)

        # ============================================
        # RESUMEN FINAL
        # ============================================
        print()
        print("=" * 70)
        print("              EJEMPLO COMPLETADO EXITOSAMENTE                     ")
        print("=" * 70)
        print("  [OK] SINGLETON   - CultivoServiceRegistry (instancia unica)       ")
        print("  [OK] FACTORY     - Creacion de cultivos                          ")
        print("  [OK] OBSERVER    - Sistema de sensores y eventos                 ")
        print("  [OK] STRATEGY    - Algoritmos de absorcion de agua               ")
        print("=" * 70)

    except SuperficieInsuficienteException as e:
        # Excepcion de negocio: superficie insuficiente
        print(f"\n{e.get_full_message()}", file=sys.stderr)
        print(f"Detalles: {e.get_user_message()}", file=sys.stderr)
        if e.get_superficie_requerida() > 0:
            print(f"  - Superficie requerida: {e.get_superficie_requerida():.2f} m2", file=sys.stderr)
            print(f"  - Superficie disponible: {e.get_superficie_disponible():.2f} m2", file=sys.stderr)

    except PersistenciaException as e:
        # Excepcion de negocio: error de persistencia
        print(f"\n{e.get_full_message()}", file=sys.stderr)
        print(f"Detalles: {e.get_user_message()}", file=sys.stderr)
        print(f"Tipo de operacion: {e.get_tipo_operacion().value}", file=sys.stderr)
        if e.get_cause():
            print(f"Causa: {str(e.get_cause())}", file=sys.stderr)

    except KeyboardInterrupt:
        print("\n\nOperacion interrumpida por el usuario", file=sys.stderr)
        sys.exit(1)

    except ValueError as e:
        # Validacion de argumentos
        print(f"\nError de validacion: {str(e)}", file=sys.stderr)

    except Exception as e:
        # Error no esperado
        print("\nError inesperado del sistema", file=sys.stderr)
        print(f"Mensaje: {str(e)}", file=sys.stderr)
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

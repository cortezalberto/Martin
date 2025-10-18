"""
Servicio para operaciones sobre RegistroForestal.
Contiene lógica de persistencia y visualización de datos.

REFACTORIZADO: Usa el Singleton de CultivoServiceRegistry.
PATRÓN APLICADO: Utiliza SINGLETON para acceder al registry centralizado.
"""
# Standard library
import os
import pickle
import sys
from typing import TYPE_CHECKING

# Local application
from python_forestacion.servicios.cultivos.cultivo_service_registry import CultivoServiceRegistry

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal
    from python_forestacion.entidades.cultivos.cultivo import Cultivo


class RegistroForestalService:
    """
    Servicio para operaciones sobre RegistroForestal.
    REFACTORIZADO: No almacena referencia al Singleton, accede directamente cuando necesario.
    """

    def mostrar_datos(self, registro: 'RegistroForestal') -> None:
        """
        Muestra todos los datos del registro forestal en consola.

        Args:
            registro: El registro a mostrar
        """
        print("REGISTRO FORESTAL")
        print("=================")
        print(f"Padrón:      {registro.get_id_padron()}")
        print(f"Propietario: {registro.get_propietario()}")
        print(f"Avalúo:      {registro.get_avaluo()}")
        print(f"Domicilio:   {registro.get_tierra().get_domicilio()}")
        print(f"Superficie: {registro.get_tierra().get_superficie()}")
        print(f"Cantidad de cultivos plantados: {len(registro.get_plantacion().get_cultivos())}")
        print("Listado de Cultivos plantados")
        print("____________________________")

        for cultivo in registro.get_plantacion().get_cultivos():
            self._mostrar_datos_cultivo(cultivo)

    def _mostrar_datos_cultivo(self, cultivo: 'Cultivo') -> None:
        """
        Delega mostrar datos al servicio específico del cultivo.
        REFACTORIZADO: Usa Registry Pattern eliminando isinstance cascades.
        REFACTORIZADO: Accede directamente al Singleton sin almacenar referencia.

        Args:
            cultivo: El cultivo a mostrar
        """
        # Acceso directo al Singleton
        registry = CultivoServiceRegistry.get_instance()
        registry.mostrar_datos(cultivo)

    def persistir(self, registro: 'RegistroForestal') -> None:
        """
        Persiste el registro forestal en disco mediante serialización.
        Los archivos se guardan en el directorio 'data' del proyecto.

        Args:
            registro: El registro a persistir

        Raises:
            PersistenciaException: Si ocurre un error durante la escritura
        """
        from python_forestacion.excepciones.persistencia_exception import (
            PersistenciaException,
            TipoOperacion
        )
        from python_forestacion.excepciones.mensajes_exception import MensajesException

        nombre_archivo = f"data/{registro.get_propietario()}.dat"
        fos = None

        try:
            # Crear directorio data si no existe
            data_dir = "data"
            if not os.path.exists(data_dir):
                os.makedirs(data_dir)

            # Abrir archivo y serializar
            fos = open(nombre_archivo, 'wb')
            pickle.dump(registro, fos)

            print(MensajesException.get_persistencia_exitosa_message(registro.get_propietario()))

        except FileNotFoundError as ex:
            raise PersistenciaException(
                TipoOperacion.ESCRITURA,
                nombre_archivo,
                ex
            )
        except IOError as ex:
            raise PersistenciaException.from_io_exception(
                TipoOperacion.ESCRITURA,
                nombre_archivo,
                ex
            )
        finally:
            # Asegurar cierre de recursos
            if fos is not None:
                try:
                    fos.close()
                except IOError as e:
                    print(f"Error al cerrar recursos de escritura: {e}", file=sys.stderr)

    @staticmethod
    def leer_registro(propietario: str) -> 'RegistroForestal':
        """
        Lee un registro forestal desde disco mediante deserialización.
        Lee archivos del directorio 'data' del proyecto.

        Args:
            propietario: Nombre del propietario (nombre del archivo)

        Returns:
            RegistroForestal recuperado

        Raises:
            PersistenciaException: Si ocurre un error durante la lectura
            ValueError: Si el propietario es nulo o vacío
        """
        from python_forestacion.excepciones.persistencia_exception import (
            PersistenciaException,
            TipoOperacion
        )
        from python_forestacion.excepciones.mensajes_exception import MensajesException

        if propietario is None or propietario.strip() == "":
            raise ValueError("El nombre del propietario no puede ser nulo o vacío")

        nombre_archivo = f"data/{propietario}.dat"
        fis = None
        registro = None

        try:
            fis = open(nombre_archivo, 'rb')
            registro = pickle.load(fis)

            print(MensajesException.get_lectura_exitosa_message(propietario))

        except FileNotFoundError as ex:
            raise PersistenciaException(
                TipoOperacion.LECTURA,
                nombre_archivo,
                ex
            )
        except IOError as ex:
            raise PersistenciaException.from_io_exception(
                TipoOperacion.LECTURA,
                nombre_archivo,
                ex
            )
        except (pickle.UnpicklingError, AttributeError, EOFError, ImportError, IndexError) as ex:
            raise PersistenciaException.from_class_not_found_exception(nombre_archivo, ex)
        finally:
            # Asegurar cierre de recursos
            if fis is not None:
                try:
                    fis.close()
                except IOError as e:
                    print(f"Error al cerrar recursos de lectura: {e}", file=sys.stderr)

        return registro

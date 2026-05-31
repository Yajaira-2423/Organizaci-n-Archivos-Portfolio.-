# Proyecto 2: Actividad de Evaluación – ABPj - Control de Acceso

##  Descripción del Sistema
Módulo de software diseñado para la gestión y validación de permisos de usuarios en un sistema de control de acceso físico/digital, requiriendo persistencia estructurada y segura.

##  Justificación Científica del Formato
* **Formato Seleccionado:** `.json` / `.xml` (Serialización Jerárquica).
* **Justificación de Ingeniería:** Se seleccionó el formato JSON para el almacenamiento de credenciales y políticas de configuración debido a su flexibilidad jerárquica y velocidad de acceso mediante el mapeo directo a diccionarios en memoria RAM. Este formato estructurado elimina la rigidez de las filas planas y permite buscar registros específicos por claves (*keys*) optimizando las consultas de verificación de identidad sin necesidad de parsear el archivo secuencialmente desde el inicio.

##  Operaciones de Archivos Implementadas
* `json.load()`: Deserialización de flujos de bytes a estructuras nativas de Python para lectura rápida.
* `json.dump()`: Serialización estructurada e indentada para el registro inmediato de nuevos usuarios.
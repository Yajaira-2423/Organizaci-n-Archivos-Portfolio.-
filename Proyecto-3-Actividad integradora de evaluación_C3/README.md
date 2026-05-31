# Proyecto 3: Actividad Integradora de Evaluación - Corte 3

## Descripción del Sistema
Mecanismo avanzado de almacenamiento que simula un sistema de archivos indexado o de organización binaria para agilizar las operaciones de búsqueda y recuperación en grandes colecciones de datos.

##  Justificación Científica del Formato
* **Formato Seleccionado:** Archivos Indexados / Estructuras Binarias.
* **Justificación de Ingeniería:** La organización de archivos indexados fue implementada para separar los datos físicos de un índice de búsqueda en memoria. Mientras que la información se mantiene compacta en disco, el índice mapea identificadores únicos asociados a posiciones exactas de bytes (`seek`). Esto permite pasar de un orden de búsqueda lineal ($O(N)$) a uno directo ($O(1)$), reduciendo los tiempos de espera del usuario final a gran escala en un entorno crítico.

##  Operaciones de Archivos Implementadas
* `seek()`: Desplazamiento preciso del puntero del archivo a una posición binaria calculada.
* `tell()`: Rastreo de posiciones de bytes para la correcta construcción del archivo de índice separado.
# Proyecto 1: Actividad de Evaluación Corte 1 (Data-Bridge)

## Descripción del Sistema
Este sistema implementa un puente de datos (*data-bridge*) encargado de la captura secuencial de flujos de información simulada proveniente de sensores de monitoreo, gestionando la persistencia de datos en sistemas de archivos locales.

## 🛠️ Justificación Científica del Formato
* **Formato Seleccionado:** `.txt` / `.csv` (Secuencial Plano).
* **Justificación de Ingeniería:** Se utilizaron archivos secuenciales de texto plano para el volcado de eventos síncronos debido a su mínimo impacto en el rendimiento de entrada/salida ($I/O$). Al abrir los archivos en modo de anexado (`append` o `'a'`), el sistema operativo no necesita reescribir el archivo completo ni cargar metadatos complejos en la memoria RAM, garantizando tiempos de escritura cíclica constantes ($O(1)$) ideales para ráfagas continuas de datos.

##  Operaciones de Archivos Implementadas
* `open()` / `close()`: Control de punteros de archivo de forma segura mediante bloques de contexto (`with`).
* `write()`: Escritura directa y formateada por comas para compatibilidad matricial.
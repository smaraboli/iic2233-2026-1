# Tarea 0: DCColores 🟧⬛🟦

`Desarrolla el archivo aquí utilizando lo estipulado en el archivo "README_inicial.md`

## Consideraciones Generales
El código del módulo tablero permite inicializar tableros y usar los métodos cambiar_color, aplicar_cambios y validar_solucion con éxito (tests públicos 0, 1, 2 y 3). 
Sin embargo, el algoritmo de backtracking para encontrar_solucion no fue completado y el método optimizar_solucion no logra eliminar cambios redundantes, ya sean pares o impares.

Por el lado de DCColores, un error al intentar extraer la meta de los archivos .chg en cargar_tablero no permite inicializar la clase, arrojando errores para tanto cargar_tablero como para guardar_cambios.

Este error se extiende en el test de integración y del menú. Si bien creo que el menú en el modulo main funciona bien, sospecho que los errores y falencias de las funciones llamadas hacen que se provoquen los errores en el test público. Sin embargo, no estoy seguro de esto.

### Cosas implementadas y no implementadas

### DCCortaramas (según la distribución de puntajes) (48,8%)
### 🟠 Tablero
Se desarrollaron de manera exitosa cambiar_color, aplicar_cambios y validar_solución, pero de manera errónea encontrar_solución y optimizar_solucion.
### ❌ DCColores
Se llama a cargar_tableros en la inicialización, pero como este método tiene un problema con el índice k en la línea 73 (no confundir con línea similar en la línea 40 del mismo método), no se puede inicializar la clase, arrojando errores en los tests correspondientes a este método y al de guardar_cambios.

### ❌ Test de Integración
Al no lograr inicializarse una instancia de dccolores, este test también fracasa.

#### Menú: 30 pts (34,9%)
##### ❌ Interacción
No se logra interactuar con el menú mediante la terminal y main.py por el mismo error mencionado anteriormente al inicializar dccolores.
##### 🟠 Menú de Juego & Menú de Acciones
Si bien no se logra interactuar con él, creo que el desarrollo del menú de juegos es funcional, al igual que el del menú de acciones. Estos interactúan entre sí para ir y volver con el llamado de sus respectivas funciones. No obstante, no puedo asegurar su funcionamiento, pues no lo he probado debido a la falta de interacción por el error ya mencionado.


#### Aspectos Generales: 14 pts (16,3%)
##### ✅ Modularización
Los modulos se encuentran bien definidos acorde al enunciado y el .gitignore funciona como fue pedido.
##### ✅ PEP8
Se sigue en todos los archivos la guía de estilo PEP8 gracias también a la extensión PEP8 de VSCode. También en todo momento se utiliza el idioma español para los comentarios, nombres de variables, atributos y funciones, etc (a excepción de las funciones y objetos de Python que están en inglés).

## Ejecución
Si bien no funciona, se debe ejecutar main.py desde la terminal y mediante ella se puede interactuar con el juego ingresando inputs que crean y leen archivos y utilizan los métodos de los módulos tablero y dccolores.

## Librerías
El módulo tablero usa la librería copy.
El módulo dccolores usa la librería os, el módulo tablero y la función tablero_a_texto de visualizador.pyc.
El módulo main usa la librería sys, los módulos tablero y dccolores y la función tablero_a_texto de visualizador.pyc.

## Referencias de código externo
Si bien no utilicé código externo (a excepción de un par de correcciones de ChatGPT en cargar_tablero), si busqué y recopilé fuentes para el uso de ciertos aspectos de Python. Están disponibles en donde se usaron en los módulos respectivos, pero los adjunto todos acá de igual forma:

https://docs.python.org/3/library/copy.html
https://www.geeksforgeeks.org/dsa/introduction-to-backtracking-2/
https://docs.python.org/3/tutorial/datastructures.html
https://docs.python.org/3/library/sys.html

## Actualizaciones Tarea

| Fecha | Actualización |
| 19/03 | ÚLTIMO COMMIT Dejar como comentarios algunas cosas en tablero, cambiar depth y counter a español, y el README final actualizado|
| 19/03 | Error arreglado con tuple() en tablero|
| 19/03 | menu terminado |
| 19/03 | Avance DCColores y menu |
| 19/03 | Avance DCColores |
| 19/03 | Borrando archivos innecesarios del repositorio online (.gitignore parte 3) |
| 19/03 | .gitignore parte 2 |
| 19/03 | .gitignore |
| 19/03 | Avances DCColores, creación de main y corrección a tablero |
| 18/03 | optimizar_solucion listo pero encontrar_solucion no  |
| 18/03 | Empezando con backtracking |
| 17/03 | Avance clase tablero |
| 17/03 | Actualización archivo de pruebas |
| 15/03 | Avances clase tablero y un archivo provisional para pruebas|
| 12/03 | Se sube la tarea al Syllabus. |
| 12/03 | Se suben las carpetas y archivos base faltantes (`test_publicos/`, `data/` y `visualizador.pyc`). |
| 16/03 | Se corrigen los test públicos de los métodos `encontrar_solucion` y `optimizar_solucion`. |

# Tarea 1: DCClue

## Consideraciones generales
El código corre el juego acorde a lo estipulado por las reglas del enunciado. Logra crear el archivo pistas.csv, crear y recorrer el historial de consultas y guardar la partida. 

Sin embargo, presenta limitaciones a la hora de cargar la partida. Si bien se carga, hay errores al volver a guardar la partida una vez cargada, al igual que posiblemente que en otras partes del juego. No estoy exactamente seguro del error aqui, pero sospecho que tiene que ver con el paso de objetos a string y viceversa. 

Además, hay algunas implementaciones para evitar leer archivos no existentes, pero no contra archivos de nombre correcto pero que tienen contenido que no sigue el formato dado en el enunciado. Estos podrian llevar a errores o tal vez a que siga funcionando el juego, pero de manera errónea.

### Cosas implementadas y no implementadas

#### 🟠 Archivos
Se leen los archivos maestros y se crea pistas.csv. Puede haber errores con corrupción o rutas faltantes.

Se guarda la partida en un csv con el nombre del usuario. Se carga la partida, pero con algunos errores. Además, se informan archivos no existentes, pero no corruptos.

#### ✅ Inicio de partida
El nombre es validado, la triada sorteada con el modulo random de Python y las pistas son distribuidas de forma correcta.

#### ✅ Rondas y movimiento
Se cumple el funcionamiento de dados y rotacion de personajes por las habitaciones, máximo uno en cada una y en una no hay Nadie. También está el pasaje secreto acorde a las reglas.
Nota: Si la misma habitacion sale en ambos dados, se dan dos opciones identicas, pero estas resultarán en ir a la misma habitacion con la misma persona dentro.

#### 🟠 Sistema de consultas
Las consultas se realizan en orden Personaje, Arma y Habitacion. Estas están limitadas por lo que termine escogiendo el jugador al armar la consulta, la habitacion actual y el numero de respuestas del personaje al que se pregunta. 

Las respuestas son coherentes con la triada culpable. Puede que haya algún error con los personajes respondiendo más de una vez por el mismo elemento, pero no estoy seguro.

#### ✅ Descarte y Pistas
El descarte es correcto en todo momento (a excepcion de cuando se combina con la carga de una partida tal vez), en tanto el menú pistas, acusación y consultas.

#### ✅ Acusación y Fin de Juego
Hay verificación correcta, permite ver el historial y se termina la partida.

#### ✅ Menús, Robustez e Historial
Los menús son a prueba de inputs no en las opciones disponibles, se limpia la terminal en varias ocasiones para retener claridad. El menú historial muestra paginado de 3 en 3 consultas.

#### 🟠 Programación Orientada a Objetos
Se implementan algunas clases para el EstadoDeJuego, Personaje, Arma y Habitacion, al igual que una clase abstracta Objeto para las últimas tres. Sin embargo, no se implementa polimorfismo, decorador y multiherencia.

Respecto a las estructuras de datos requeridas, se usa un dict de sets para las pistas que va acumulando el jugador. Esto es útil para agilizar el tiempo de búsqueda y porque las pistas no necesitan un orden en particular. Además, se usa un dict para ir cambiando de menús en main.py. Esta es una manera eficiente de usar sólo un while para mantener el ciclo del juego. Esta última inclusión fue hecha asistido por IA.

Finalmente, el diagrama UML muestra casi todas las clases implementadas en el código. Este es limitado, ya que pocas clases fueron finalmente utilizadas.

#### Uso de IA
La IA fue utilizada en esta tarea en varios aspectos. Las principales contribuciones fueron el paginado del historial de consultas y el while con el diccionario en main. Además, se utilizó para corregir errores en el código, para preguntar por el formalismo de ciertas funciones o clases en Python, generación de código, entre otras.

Además, se le planteó cambiar los menús a clases, pero esto no fue finalmente implementado.

Aquí dejo las conversaciones:
https://chatgpt.com/share/69d9896f-94f4-83e9-abc4-6eae8de16b44
https://chatgpt.com/share/69d98954-49b0-83e9-84bd-b6cd8d504fb0
https://chatgpt.com/share/69d9893c-c0c8-83e9-87bc-bca40a486b88

## Ejecución
Para jugar el juego, debe existir el directorio /data con los archivos maestros armas.csv, habitaciones.csv y personajes.csv. Además, la lista completa de archivos .py es:

* acusacion.py
* armas.py
* consultas.py
* dcclue.py
* guardar_partida.py
* habitaciones.py
* historial_de_consultas.py
* inicio.py
* main.py
* menu_habitacion.py
* pistas.py
* sospechosos.py
* turno.py

Con estas condiciones, solo debe ejecutarse main.py desde python en la terminal del directorio donde se encuentre.

## Actualizaciones Tarea

| Fecha | Actualización |

| 10/04 | README actualizado y UML adjunto en docs |

| 10/04 | Listo guardar y cargar partida, con algunas limitaciones y errores |

| 09/04 | A prueba de archivos no existentes (falta corruptos) y empezando historial de consultas |

| 06/04 | Gran avance. Consultas, pistas, acusacion y resultados listos. |

| 06/04 | Pequeño avance en consultas y pistas |

| 05/04 | Menu consultas casi listo |

| 05/04 | Menu habitacion y turno. Empezando con consultas y pistas |

| 05/04 | Empezando menu dcclue, archivo pistas ya creado |

| 03/04 | Lectura archivos maestros |

| 02/04 | Commit inicial. Avance menu inicio |

| 26/03 | Se sube la tarea al Syllabus. |

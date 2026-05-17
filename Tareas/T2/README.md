# Tarea 2: DCCornucopia ⚡🐁⭕

## Consideraciones generales

El código se implementó parcialmente, lográndose la mayoría del backend, y el frontend en parcialidad.

## Cosas implementadas y no implementadas

🟠✅❌

### ✅ Carga de datos
Todas estas funciones fueron implementadas con éxito. 

Se encuentran en el archivo carga_archivos.py dentro del directorio /backend.

### ✅ Consultas que usan sólo datos de archivos
Todas estas funciones fueron implementadas exitosamente. Igualmente, todos los métodos de NodoLigado pudieron desarrollarse sin mayores problemas.

Todas estas funciones se encuentran en el archivo consultas_archivos.py dentro del directorio /backend.

### 🟠 Consultas de ejecución y simulación
Solo algunas de estas funciones fueron implementadas con éxito. 
Estas son las funciones avanzar_produccion (test 10), crear_recursos (test 11) agregar_recursos (test 12) y habitat_creables (test 14).
El resto están vacías.
Las funciones se encuentran en el archivo consultas_ejecución.py dentro del directorio /backend a excepción de simular, que está en consultas.py en el mismo directorio.

### 🟠 Interfaz Gráfica e Interacción
Esta sección fue implementada parcialmente. 
Se crearon las tres ventanas y se puede acceder a cada una de ellas por los botones correspondientes.

Las ventanas de Inicio e Índice están implementadas en su totalidad. Un pequeño detalle es que al ingresar a Índice sin haber seleccionado las carpetas de datos y sprites (que deben ser las que contienen los .csv y archivos en formato .png respectivamente) o volviendo a Inicio y cambiando las carpetas, pueden haber algunas dificultades de visualización.

Por otro lado, la ventana de Simulación no se alcanza a completar, mostrándose la mayoría de los elementos mínimos requeridos pero sin la funcionalidad acorde (a excepción del botón Regresar).

## Uso de IA
Utilicé IA en varios segmentos de la tarea. Mayoritariamente para revisar, corregir y generar código, comprender el enunciado y errores resultantes de los test cases al igual que para preguntas de contenido. Las principales contribuciones fueron en las funciones cargar_habitat_objeto, recursos_a_partir_de_recurso y habitat_creables. También fue un gran aporte en el frontend, por ejemplo, para hacer un grid scrolleable con QScrollArea y widgets encapsulantes.

Aquí dejo las conversaciones:

https://chatgpt.com/share/6a07b175-7778-83e9-b371-421c73b01c94

https://chatgpt.com/share/6a07b189-a974-83e9-a642-0ca3a62773c0

https://chatgpt.com/share/6a07b197-7b40-83e9-b9ce-487a261e11dd

https://chatgpt.com/share/6a07b1cb-0b2c-83e9-a8cd-1b14ad77dc9a

https://chatgpt.com/share/6a09fea3-263c-83e9-b932-8272bc4549ed

https://chatgpt.com/share/6a0a4410-413c-83e9-9702-4cf0a945e43c

## Ejecución
Para ejecutar el código del backend, se deben hacer los tests a consultas.py, que tiene importadas las funciones de los otros archivos de /backend.

Para ejecutar el frontend es necesario ejecutar el archivo main.py desde el directorio T2 y que se cuente con backend/carga_archivos.py, frontend/inicio.py, frontend/indice.py y frontend/simulacion.py. Además de tener instalado Python y PyQt6 en el dispositivo correspondiente.

## Actualizaciones Tarea

| Fecha | Actualización |

| 17/05 | Commit final: Me enoja cuando lo que no puedes descifrar es algo como cabeza.insertar en vez de cabeza = cabeza.insertar... Se hizo lo que se pudo y logré bastante dentro de todo... |

| 17/05 | Tuve que repensar TOOODO en el test para hacer bien el 07, pero se logró. Ahora todas las consultas de consultas_archivos estan funcionales!! |

| 17/05 | Logré avanzar bastante con el frontend! Lo considero más entretenido que el backend... Hice menú inicio e índice y parcialmente simulación. |

| 15/05 | ups me faltaron las Consideraciones Generales del README... |

| 15/05 | test 02 completado. Faltan 08, 11, 13, 15 y 16. Actualicé el README.md como si fuera a entregar... pero dieron más plazo :D asi que ojalá lo cambie más tarde para ir añadiendo y completando la tarea! |

| 15/05 | test 14 completado. Faltan 02, 08, 11, 13, 15 y 16. Hice modularización de consultas.py en tres archivos distintos para evitar superar 400 lineas |

**| 15/05 | Se arreglan los test: `test_15_...`, `test_16_...`, `test_14` y `test_15`  |**

| 14/05 | test 12 bien, 02, 08, 11, 13 y 14 aún no |

| 13/05 | test 10 bien, 02, 08 y 11 aún no |

**| 13/05 | Se aclara ignorar la carpeta sprites dentro del Enunciado. |**

| 12/05 | tests 08 y 09, 02 y 08 aún no, pregunté por una discussion algo acerca de la 09 RECORDAR |

| 12/05 | tests 05 y 06 listos, 02 aún no, mejoras leves al READ_ME |

| 12/05 | tests 01, 03 y 04, 02 está casi pero no lo he logrado, tb READ_ME y .gitignore |

| 10/05 | tests 00 y nodoligado listosgit status |

**| 30/04 | Se sube la tarea al Syllabus. |**




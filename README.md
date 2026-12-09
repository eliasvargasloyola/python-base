# Python Bases

Este repositorio contiene ejercicios y prácticas personales para aprender y reforzar las bases de **Python**, como parte de mi formación para convertirme en **Ingeniero de IA** y, posteriormente, **Arquitecto de IA**.

El objetivo principal de este proyecto no es solo escribir código, sino entender profundamente cómo funcionan los fundamentos de la programación, ya que son la base para dominar temas más avanzados como inteligencia artificial, machine learning, automatización, análisis de datos y arquitectura de sistemas inteligentes.

## Objetivo del proyecto

Este proyecto tiene como propósito construir una base sólida en Python mediante ejercicios prácticos, lectura de código, experimentación y mejora continua.

A través de este repositorio busco:

- Comprender los fundamentos del lenguaje Python.
- Practicar la escritura de código claro y ordenado.
- Desarrollar pensamiento lógico y algorítmico.
- Aprender a estructurar soluciones paso a paso.
- Prepararme para temas avanzados de inteligencia artificial.
- Crear disciplina técnica mediante práctica constante.
- Documentar mi progreso como futuro Ingeniero y Arquitecto de IA.

## ¿Por qué Python?

Python es uno de los lenguajes más importantes en el mundo de la inteligencia artificial debido a su simplicidad, legibilidad y enorme ecosistema de librerías.

Dominar Python permite trabajar con herramientas como:

- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- TensorFlow
- PyTorch
- FastAPI
- LangChain
- OpenAI APIs

Antes de usar estas herramientas de forma avanzada, es fundamental entender bien las bases del lenguaje.

## Contenido actual del proyecto

Actualmente el repositorio incluye dos bloques principales de práctica:

### 1) `main.py` — Transaction Analyzer V2

Script principal para analizar una colección de transacciones financieras usando estructuras básicas de Python.

Incluye prácticas de:

- Variables y tipos de datos
- Listas, diccionarios y conjuntos (`set`)
- Condicionales y bucles
- Funciones
- Copias de colecciones y validación de mutabilidad
- Ordenamiento con `sort` y `key`
- Cálculo de métricas agregadas
- Impresión de reportes en consola con formato

Funcionalidades implementadas en el análisis:

- Conteo de transacciones totales, ingresos y gastos
- Cálculo de ingresos totales, gastos totales y balance disponible
- Identificación de categorías únicas
- Listado de IDs de ingresos y gastos
- Agrupación de gastos por categoría
- Orden de transacciones por monto absoluto
- Top 3 gastos individuales
- Cálculo de gasto promedio
- Detección de transacciones duplicadas por `id`
- Validación de que la colección original no se modifica
- Identificación del gasto más alto

Además, `main.py` incluye casos de prueba manuales (`CP01` a `CP06`) para validar escenarios como:

- Procesamiento normal
- Colección vacía
- Solo ingresos
- Solo gastos
- Transacciones con monto cero
- Transacciones duplicadas

### 2) `practices/comprehensions_and_slicing.py`

Ejercicio enfocado en:

- List comprehensions
- Dictionary comprehensions
- Filtros en comprehensions
- Slicing de listas (inicio, fin e inversión)

## Próximos temas

Este repositorio seguirá creciendo con nuevas prácticas, por ejemplo:

- Manejo de archivos
- Programación orientada a objetos
- Módulos y paquetes
- Manejo de errores
- Pruebas automatizadas
- Análisis de datos
- Fundamentos de machine learning
- APIs
- Automatización
- Buenas prácticas de desarrollo

## Estructura del proyecto

python-bases/
├── practices/
│   └── comprehensions_and_slicing.py
├── main.py
├── .gitignore
└── README.md

## Cómo ejecutar el proyecto

Este proyecto utiliza **Python 3**.

Para ejecutar el analizador de transacciones:

python main.py

Para ejecutar ejercicios de práctica específicos:

python practices/nombre_del_archivo.py

Por ejemplo:

python practices/comprehensions_and_slicing.py

Si estás usando un entorno virtual, actívalo antes de ejecutar el proyecto.

En Windows:

.venv\Scripts\activate

En macOS/Linux:

source .venv/bin/activate

Luego ejecuta cualquiera de los scripts:

python main.py
python practices/comprehensions_and_slicing.py

## Filosofía de aprendizaje

Este repositorio representa una etapa inicial, pero muy importante: aprender las bases correctamente.

La meta no es memorizar sintaxis, sino desarrollar criterio técnico para resolver problemas reales. Cada ejercicio es una oportunidad para fortalecer habilidades como:

- Pensamiento computacional
- Abstracción
- Análisis de problemas
- Diseño de soluciones
- Lectura y comprensión de código
- Mejora continua
- Disciplina profesional

## Ruta de crecimiento

Este proyecto forma parte de una ruta más amplia hacia el dominio de la inteligencia artificial:

1. Fundamentos de Python
2. Estructuras de datos y algoritmos
3. Programación orientada a objetos
4. Git y buenas prácticas de desarrollo
5. Matemáticas para IA
6. Análisis de datos
7. Machine Learning
8. Deep Learning
9. MLOps
10. Sistemas con IA generativa
11. Arquitectura de soluciones de IA
12. Diseño de plataformas inteligentes escalables

## Meta personal

Mi meta es convertirme en un profesional capaz de **entender, construir, explicar y diseñar soluciones de inteligencia artificial desde sus fundamentos hasta su arquitectura**.

Este repositorio es el punto de partida de ese camino.

## Estado del proyecto

Proyecto en progreso con avances en:

- Análisis de datos básicos en consola
- Comprehensions y slicing
- Diseño de casos de prueba manuales para distintos escenarios

Se irá actualizando conforme avance el aprendizaje y se agreguen nuevos ejercicios, conceptos y prácticas.

## Autor

Proyecto personal de aprendizaje de Python orientado al camino profesional hacia Ingeniería y Arquitectura de Inteligencia Artificial.

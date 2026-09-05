# Proyecto Urban Grocers 
## Automatización de Pruebas de API: Creación de Kits de Usuario

# QA Automation - Urban Grocers API (Create Kit Tests)

## Descripción del Proyecto
Este proyecto contiene una suite completa de pruebas automatizadas desarrollada en Python para validar las reglas de negocio, los límites de caracteres y el manejo de errores del endpoint de creación de kits de productos (`/api/v1/kits`) en la plataforma Urban Grocers. El framework de pruebas está diseñado bajo principios de modularidad, reutilización de código y separación de responsabilidades para garantizar la escalabilidad y el mantenimiento continuo.

## Fuente de Documentación
La especificación de la API, los contratos de las solicitudes (endpoints, métodos HTTP, cabeceras requeridas como `Authorization: Bearer {authToken}`) y los códigos de respuesta esperados fueron consultados y tomados de la documentación técnica oficial del sistema (generada mediante **apiDoc**).

## Tecnologías y Técnicas Utilizadas

### Tecnologías:
*   **Python (v3.12+)**: Lenguaje de programación principal para la lógica de pruebas.
*   **Pytest**: Framework de pruebas encargado de la recolección, ejecución y reporte de los casos de prueba.
*   **Requests**: Librería HTTP para realizar las peticiones `POST` a los endpoints de la API.
*   **PyCharm**: Entorno de desarrollo integrado (IDE) utilizado para la gestión del proyecto, control de versiones y ejecución del entorno virtual (`venv`).

### Técnicas de QA y Automatización:
*   **Análisis de Valores Límite (Boundary Value Analysis - BVA)**: Aplicado en las pruebas de longitud del campo `name` (evaluando los extremos permitidos de 1 y 511 caracteres, así como los desbordamientos de 0 y 512 caracteres).
*   **Pruebas Positivas y Negativas**: Validación tanto de flujos exitosos (`201 Created`) como de control de errores y restricciones del sistema (`400 Bad Request`).
*   **Modularización y Estructura por Capas**: 
    *   `configuration.py`: Almacenamiento centralizado de URLs y rutas base.
    *   `data.py`: Diccionarios de datos base (headers, payloads de usuario y kits).
    *   `sender_stand_request.py`: Módulo encapsulador de peticiones HTTP e inyección dinámica de cabeceras.
    *   `create_kit_name_kit_test.py`: Módulo de aserciones e implementación de pruebas de Pytest.
*   **Protección de Datos (Método `.copy()`)**: Uso estricto de copias de los diccionarios base para evitar efectos colaterales (mutación de datos) entre pruebas concurrentes.

## Requisitos e Instalación

1. Asegúrate de tener Python instalado y abre el proyecto en PyCharm.
2. Configura e inicia tu entorno virtual, luego instala las dependencias ejecutando en la terminal integrada:
   ```bash
   pip install requests pytest

Ejecución de Pruebas
Para ejecutar la suite completa de pruebas automatizadas, utiliza el siguiente comando en la terminal:

pytest create_kit_name_kit_test.py


Matriz de Casos de Prueba Implementados

Pruebas Positivas (Expected 201 Created)

1.- Límite inferior permitido (1 caracter):
Payload: {"name": "a"}
Resultado: 201 Created (Coincidencia exacta del campo).

2.- Límite superior permitido (511 caracteres):
Payload: {"name": "Abcdab...abC"}
Resultado: 201 Created (Procesamiento del límite máximo permitido).

3.- Soporte de caracteres especiales:
Payload: {"name": "\"№%@\","}
Resultado: 201 Created (Manejo correcto de codificación y símbolos).

4.- Soporte de espacios en el nombre:
Payload: {"name": " A Aaa "}
Resultado: 201 Created (Admisión de espacios en blanco).

5.- Soporte de números en formato de texto:
Payload: {"name": "123"}
Resultado: 201 Created (Aceptación de cadenas numéricas válidas).

Pruebas Negativas (Expected 400 Bad Request)

1.- Límite inferior no permitido (0 caracteres / Vacío):
Payload: {"name": ""}
Resultado Esperado: 400 Bad Request. (Incidencia detectada: La API responde incorrectamente con 201).

2.- Límite superior no permitido (512 caracteres):
Payload: {"name": "Abcdab...abcD"}
Resultado Esperado: 400 Bad Request. (Incidencia detectada: La API responde incorrectamente con 201).

3.- Ausencia total del parámetro en el cuerpo:
Payload: {}
Resultado Esperado: 400 Bad Request. (Incidencia detectada: El servidor genera un error crítico respondiendo con un código 500).

4.- Tipo de dato incorrecto (Número en lugar de String):
Payload: {"name": 123}
Resultado Esperado: 400 Bad Request.
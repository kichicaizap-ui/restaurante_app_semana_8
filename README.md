# Sistema de Restaurante con aplicación de principios SOLID

## Estudiante

**Katrin Iveth Chicaiza Paucar**

---

# Descripción del proyecto

Este proyecto consiste en el desarrollo de un sistema básico de restaurante implementado en Python utilizando Programación Orientada a Objetos (POO) y una arquitectura modular.

El sistema se ejecuta mediante consola y permite registrar productos, bebidas y clientes, además de visualizar la información almacenada durante la ejecución del programa.

El objetivo principal es demostrar la aplicación de los principios SOLID, especialmente la Responsabilidad Única (SRP), el principio Abierto/Cerrado (OCP) y el principio de Sustitución de Liskov (LSP), manteniendo un proyecto organizado, fácil de comprender y preparado para futuras ampliaciones.

---

# Objetivo del proyecto

Desarrollar una aplicación orientada a objetos que permita administrar de forma sencilla los productos, bebidas y clientes de un restaurante, aplicando una correcta separación de responsabilidades entre las clases.

Durante el desarrollo del proyecto se busca comprender cómo una buena organización del código facilita su mantenimiento, reutilización y crecimiento sin modificar innecesariamente las clases existentes.

---

# Estructura del proyecto

```text
restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── bebida.py
│   └── cliente.py
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
│
├── main.py
└── README.md
```

La organización del proyecto sigue una arquitectura modular donde cada carpeta posee una responsabilidad claramente definida.

---

# Organización del proyecto

## Carpeta modelos

La carpeta **modelos** contiene las clases que representan las entidades principales del sistema.

Cada clase modela un objeto del mundo real y almacena únicamente la información que le corresponde.

Está conformada por:

- Producto
- Bebida
- Cliente

Estas clases representan los datos y el comportamiento propio de cada entidad.

---

## Carpeta servicios

La carpeta **servicios** contiene la lógica principal de la aplicación.

En este proyecto existe la clase **Restaurante**, cuya responsabilidad consiste en administrar la información registrada por el sistema.

Entre sus funciones principales se encuentran:

- Registrar productos.
- Registrar bebidas.
- Registrar clientes.
- Listar productos.
- Listar clientes.
- Validar códigos de productos repetidos.
- Validar identificaciones de clientes repetidas.

Esta clase no solicita información al usuario ni controla el menú principal.

---

## Archivo main.py

El archivo **main.py** representa el punto de entrada del programa.

Su responsabilidad consiste en:

- Mostrar el menú principal.
- Solicitar información mediante teclado.
- Crear los objetos necesarios.
- Llamar a los métodos del servicio Restaurante.
- Presentar los resultados obtenidos.

De esta forma se mantiene separada la interacción con el usuario de la lógica del sistema.

---

# Funcionalidades implementadas

El sistema permite realizar las siguientes operaciones:

- Registrar productos.
- Registrar bebidas.
- Registrar clientes.
- Visualizar los productos registrados.
- Visualizar los clientes registrados.
- Validar códigos de productos duplicados.
- Validar identificaciones de clientes duplicadas.

Toda la información permanece almacenada en memoria durante la ejecución del programa.

---

# Relación entre Producto y Bebida

La clase **Producto** representa la información común de cualquier producto del restaurante.

La clase **Bebida** hereda de **Producto**, ya que una bebida también es un producto.

Además de los atributos heredados, incorpora un atributo propio llamado **tamaño**, que permite almacenar la presentación de la bebida.

La relación de herencia utilizada es la siguiente:

```text
Producto
│
└── Bebida
```

Gracias a esta relación es posible ampliar el sistema sin modificar el funcionamiento general del servicio Restaurante.

---

# Aplicación de los principios SOLID

## S — Principio de Responsabilidad Única (SRP)

### Definición

Este principio establece que cada clase debe tener una única responsabilidad dentro del sistema.

### Aplicación en el proyecto

Cada componente cumple una función específica.

- **Producto** representa únicamente un producto del restaurante.
- **Bebida** representa únicamente una bebida.
- **Cliente** representa únicamente un cliente.
- **Restaurante** administra las colecciones de productos y clientes.
- **main.py** controla únicamente la interacción con el usuario.

### Beneficio obtenido

La separación de responsabilidades permite que el código sea más claro, organizado y sencillo de mantener.

---

## O — Principio Abierto/Cerrado (OCP)

### Definición

Un sistema debe estar abierto para incorporar nuevas funcionalidades, pero cerrado para modificar el código que ya funciona correctamente.

### Aplicación en el proyecto

El sistema fue ampliado mediante la clase **Bebida**, que hereda de **Producto**.

No fue necesario modificar la lógica principal del servicio Restaurante para registrar bebidas.

El mismo método permite registrar tanto productos como bebidas.

### Beneficio obtenido

En el futuro será posible incorporar nuevos tipos de productos, como:

- Postres
- Entradas
- Combos

Únicamente creando nuevas clases que hereden de **Producto**, sin modificar el resto del sistema.

---

## L — Principio de Sustitución de Liskov (LSP)

### Definición

Una clase hija debe poder utilizarse en lugar de su clase padre sin alterar el funcionamiento esperado del programa.

### Aplicación en el proyecto

El servicio Restaurante administra una única colección de objetos de tipo **Producto**.

Dentro de esa colección pueden almacenarse indistintamente:

- Producto
- Bebida

Durante el listado se utiliza el mismo método:

```python
producto.mostrar_informacion()
```

Cada objeto responde con su propia implementación, sin que el servicio necesite comprobar el tipo del objeto.

### Beneficio obtenido

El código es más limpio, evita condiciones innecesarias y facilita el crecimiento del sistema.

---

# Aplicación del polimorfismo

El polimorfismo se demuestra cuando distintas clases implementan un mismo método produciendo resultados diferentes.

En este proyecto:

- Producto implementa `mostrar_informacion()`.
- Bebida sobrescribe `mostrar_informacion()`.

Durante el listado, el servicio simplemente ejecuta:

```python
producto.mostrar_informacion()
```

Python determina automáticamente cuál implementación utilizar según el tipo del objeto.

---

# Flujo general del programa

```text
Usuario
    │
    ▼
Selecciona una opción del menú
    │
    ▼
main.py solicita la información
    │
    ▼
Se crea un objeto Producto, Bebida o Cliente
    │
    ▼
Restaurante procesa la operación
    │
    ▼
Se actualizan las colecciones
    │
    ▼
Se presenta el resultado al usuario
```

Este flujo mantiene claramente separadas las responsabilidades entre los diferentes componentes del sistema.

---

# Buenas prácticas implementadas

Durante el desarrollo del proyecto se aplicaron diversas buenas prácticas de programación, entre ellas:

- Arquitectura modular.
- Separación de responsabilidades.
- Uso de herencia cuando existe una relación válida.
- Aplicación de polimorfismo.
- Encapsulamiento mediante atributos protegidos.
- Uso de propiedades (`@property`).
- Métodos documentados mediante docstrings.
- Uso de clases abstractas (ABC).
- Anotaciones de tipos de datos (Type Hints).
- Validación de códigos e identificaciones duplicadas.
- Nombres descriptivos para clases, métodos y atributos.

Estas prácticas permiten obtener un código más legible, mantenible y preparado para futuras mejoras.

---

# Tecnologías utilizadas

- Python 3
- Programación Orientada a Objetos (POO)
- Visual Studio Code
- Git
- GitHub

---

# Ejecución del proyecto

Ubicarse dentro de la carpeta principal del proyecto y ejecutar:

```bash
python main.py
```

En algunos sistemas también puede ejecutarse mediante:

```bash
python3 main.py
```

---

# Reflexión

El desarrollo de este proyecto me permitió comprender que una buena organización del código es tan importante como el funcionamiento del programa. Aplicar los principios SOLID ayudó a distribuir correctamente las responsabilidades entre las clases, facilitando la lectura, el mantenimiento y la posibilidad de ampliar el sistema sin modificar su estructura principal. Además, el uso de herencia y polimorfismo permitió reutilizar código y demostrar cómo diferentes objetos pueden trabajar de manera uniforme dentro de una misma colección. Esta práctica fortaleció mis conocimientos de Programación Orientada a Objetos y la importancia de diseñar aplicaciones organizadas y escalables.

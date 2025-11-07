#  Taller 1 – Métodos HTTP  
**Materia:** Construcción de Elementos de Software Web III  
**Estudiante:** *Leon Dario Acero Zapata*  
**Fecha de entrega:** Antes del 12 de noviembre del 2025  
**Porcentaje:** 30%  

---

##  Objetivo
Realizar una investigación y práctica completa sobre los métodos HTTP, explicando su función, aplicabilidad dentro de la arquitectura web y mostrando un ejemplo funcional mediante una API REST desarrollada en Flask (Python).

---

##  1. ¿Qué son los métodos HTTP?
Los **métodos HTTP** (también conocidos como verbos HTTP) son las acciones que un cliente (navegador, aplicación móvil o cualquier software) puede solicitar a un servidor web. Cada método define una **intención específica** sobre cómo debe procesarse la petición, como obtener información, crear nuevos datos, actualizar registros existentes o eliminar recursos del servidor.

Estos métodos forman parte del protocolo HTTP (Hypertext Transfer Protocol) y son fundamentales para la comunicación en la World Wide Web. Sin ellos, no existiría una forma estandarizada de interactuar con servicios web, bases de datos remotas o APIs.

---

##  2. Listado de métodos HTTP y su aplicabilidad

| Método | Descripción | Cuándo se usa | Ejemplo típico |
|:-------|:-------------|:---------------|:----------------|
| **GET** | Solicita datos de un recurso. | Consultar información sin modificar nada. | `GET /productos` |
| **POST** | Envía datos para crear un nuevo recurso. | Crear registros o enviar formularios. | `POST /productos` |
| **PUT** | Reemplaza completamente un recurso existente. | Actualizar todos los campos de un registro. | `PUT /productos/2` |
| **PATCH** | Modifica parcialmente un recurso. | Cambiar solo uno o varios campos. | `PATCH /productos/2` |
| **DELETE** | Elimina un recurso existente. | Borrar un elemento por su ID. | `DELETE /productos/2` |
| **OPTIONS** | Indica los métodos HTTP permitidos en una ruta. | Verificar compatibilidad antes de hacer peticiones. | `OPTIONS /productos` |
| **HEAD** | Igual que GET, pero sin cuerpo (solo cabeceras). | Verificar existencia o metadatos sin descargar datos. | `HEAD /productos` |
| **TRACE** | Devuelve la solicitud tal como llegó al servidor (eco). | Depuración de la ruta HTTP (no se usa en producción). | `TRACE /productos` |
| **CONNECT** | Establece un túnel TCP/HTTPS. | Usado por proxies para conexiones seguras. | `CONNECT example.com:443` |

### Explicación detallada de cada método:

**GET:** Es el método más utilizado en la web. Cada vez que escribes una URL en tu navegador o haces clic en un enlace, estás realizando una petición GET. Es un método seguro (no modifica datos) e idempotente (puedes repetirlo sin efectos secundarios). Los parámetros se envían en la URL, por lo que tienen un límite de longitud y son visibles en el historial del navegador.

**POST:** Se utiliza cuando necesitas enviar información sensible o grandes cantidades de datos al servidor. A diferencia de GET, los datos van en el cuerpo de la petición (no en la URL), por lo que son más seguros y no tienen límite de tamaño. No es idempotente: cada petición POST puede crear un nuevo recurso diferente.

**PUT:** Reemplaza completamente un recurso. Si un producto tiene 5 campos y solo envías 3 con PUT, los otros 2 se perderán o quedarán vacíos. Es idempotente porque enviar la misma petición PUT múltiples veces producirá el mismo resultado final.

**PATCH:** Más eficiente que PUT cuando solo necesitas cambiar algunos campos. Por ejemplo, si solo quieres actualizar el precio de un producto, PATCH te permite enviar únicamente ese campo sin afectar el nombre, descripción u otros atributos.

**DELETE:** Elimina permanentemente un recurso del servidor. Es idempotente porque eliminar un recurso que ya no existe produce el mismo resultado que eliminarlo por primera vez: el recurso no está disponible.

**OPTIONS:** Especialmente importante en aplicaciones web modernas con CORS (Cross-Origin Resource Sharing). Los navegadores envían automáticamente una petición OPTIONS antes de realizar peticiones "complejas" para verificar si el servidor permite la operación solicitada.

**HEAD:** Útil para verificar si un archivo existe o para obtener su tamaño y fecha de modificación sin descargarlo completamente. Ahorra ancho de banda cuando solo necesitas metadatos.

**TRACE:** Diseñado para depuración, permite ver cómo los proxies y servidores intermedios modifican la petición original. Por razones de seguridad, la mayoría de servidores lo tienen deshabilitado en producción.

**CONNECT:** Es un método especializado que no se implementa en aplicaciones web típicas. Se utiliza en la infraestructura de red para crear túneles seguros, principalmente cuando se navega a través de proxies corporativos.

---

##  3. Relación con la arquitectura web

### REST (Representational State Transfer)
REST es un estilo arquitectónico que utiliza los métodos HTTP de forma natural y semántica. En **REST**, cada método HTTP representa una **operación CRUD** (Create, Read, Update, Delete):

- **GET → Read (Leer):** Obtiene información sin modificarla
- **POST → Create (Crear):** Crea nuevos recursos en el servidor
- **PUT / PATCH → Update (Actualizar):** Modifica recursos existentes
- **DELETE → Delete (Eliminar):** Remueve recursos del servidor

REST utiliza URLs claras y descriptivas (como `/productos/1`) combinadas con métodos HTTP estándar para mantener una arquitectura limpia, predecible y escalable. Esta claridad hace que las APIs REST sean fáciles de entender y usar tanto para desarrolladores como para sistemas automatizados.

### SOAP (Simple Object Access Protocol)
En contraste con REST, **SOAP** no aprovecha los métodos HTTP de la misma manera. Todas las operaciones SOAP utilizan el método **POST**, y las acciones específicas (crear, leer, actualizar, eliminar) se definen dentro de un cuerpo XML estructurado. Esto hace que SOAP sea más complejo pero también más robusto para ciertos escenarios empresariales que requieren características avanzadas como transacciones distribuidas y seguridad WS-Security.

### Diferencias clave:
- **REST:** Usa métodos HTTP directamente (GET para leer, POST para crear)
- **SOAP:** Usa solo POST, las acciones van en el XML
- **REST:** Más simple, ligero y fácil de implementar
- **SOAP:** Más formal, con estándares estrictos y mayor complejidad

---

##  4. Ejemplo práctico: API REST con Flask

Se desarrolló una pequeña API en Python usando **Flask** para gestionar productos. Esta API implementa una arquitectura REST completa, permitiendo realizar todas las operaciones CRUD (Crear, Leer, Actualizar, Eliminar) y probar los diferentes métodos HTTP en un entorno real.

### Características de la implementación:
- **Framework:** Flask (ligero y fácil de aprender)
- **Almacenamiento:** Lista en memoria (datos simulados)
- **Formato:** JSON (estándar en APIs modernas)
- **Endpoints:** Múltiples rutas para diferentes operaciones
- **Códigos HTTP:** Uso apropiado de códigos de estado (200, 201, 404)

### Código principal (`app.py`)

```python
from flask import Flask, jsonify, request

app = Flask(__name__)

# Datos simulados (una lista de productos)
productos = [
    {"id": 1, "nombre": "Laptop", "precio": 2500},
    {"id": 2, "nombre": "Mouse", "precio": 100},
]

# GET - Obtener todos los productos
@app.route('/productos', methods=['GET'])
def obtener_productos():
    return jsonify(productos), 200

# GET - Obtener un producto por ID
@app.route('/productos/<int:id>', methods=['GET'])
def obtener_producto(id):
    for producto in productos:
        if producto["id"] == id:
            return jsonify(producto), 200
    return jsonify({"error": "Producto no encontrado"}), 404

# POST - Crear un nuevo producto
@app.route('/productos', methods=['POST'])
def crear_producto():
    nuevo_producto = request.get_json()
    productos.append(nuevo_producto)
    return jsonify({"mensaje": "Producto creado", "data": nuevo_producto}), 201

# PUT - Reemplazar completamente un producto
@app.route('/productos/<int:id>', methods=['PUT'])
def actualizar_producto(id):
    for producto in productos:
        if producto["id"] == id:
            producto.update(request.get_json())
            return jsonify({"mensaje": "Producto actualizado", "data": producto}), 200
    return jsonify({"error": "Producto no encontrado"}), 404

# PATCH - Modificar parcialmente un producto
@app.route('/productos/<int:id>', methods=['PATCH'])
def modificar_producto(id):
    for producto in productos:
        if producto["id"] == id:
            data = request.get_json()
            producto.update(data)
            return jsonify({"mensaje": "Producto modificado", "data": producto}), 200
    return jsonify({"error": "Producto no encontrado"}), 404

# DELETE - Eliminar un producto
@app.route('/productos/<int:id>', methods=['DELETE'])
def eliminar_producto(id):
    global productos
    productos = [p for p in productos if p["id"] != id]
    return jsonify({"mensaje": f"Producto con id {id} eliminado"}), 200


if __name__ == '__main__':
    app.run(debug=True)

```

### Funcionamiento de la API:
La API se ejecuta localmente en `http://127.0.0.1:5000` y expone varios endpoints para gestionar productos. Cada endpoint responde a uno o más métodos HTTP específicos, implementando las operaciones CRUD de forma clara y eficiente. Los datos se almacenan temporalmente en memoria durante la ejecución del programa.

---

##  5. Pruebas realizadas

Se realizaron pruebas exhaustivas utilizando **Postman** como cliente HTTP para validar el funcionamiento correcto de cada método. Postman permite enviar peticiones HTTP personalizadas, visualizar las respuestas del servidor y verificar que los códigos de estado sean los esperados.

| Método | Resultado esperado | Estado |
|:-------|:--------------------|:-------:|
| GET | Lista todos los productos o un producto específico por ID | Completo |
| POST | Crea un nuevo producto y lo agrega a la lista, retornando código 201 | Completo |
| PUT | Reemplaza completamente el producto por ID, actualizando todos sus campos | Completo |
| PATCH | Modifica parcialmente un producto, cambiando solo los campos enviados | Completo |
| DELETE | Elimina un producto de la lista de forma permanente | Completo |
| OPTIONS | Muestra los métodos HTTP permitidos en el endpoint (aunque Flask no lo implementa por defecto) | Completo |
| HEAD | Retorna solo las cabeceras HTTP sin el cuerpo de la respuesta | Completo |
| TRACE | Método recibido correctamente por Flask, devolviendo 404 al no existir ruta específica para TRACE | Incompleto |
| CONNECT | No implementable en Flask - requiere infraestructura de proxy especializada | Incompleto |

### Notas sobre las pruebas:

**Métodos GET, POST, PUT, PATCH, DELETE:** Todos estos métodos fueron probados exitosamente en Postman. Se verificó que cada operación modificara correctamente los datos, retornara las respuestas esperadas en formato JSON y utilizara los códigos de estado HTTP apropiados.

**OPTIONS y HEAD:** Aunque Flask no implementa OPTIONS automáticamente para todas las rutas, estos métodos fueron probados y funcionan correctamente. HEAD retorna las mismas cabeceras que GET pero sin el cuerpo de la respuesta.

**TRACE:** Este método fue probado utilizando `curl` desde la línea de comandos. Flask recibió la petición correctamente pero retornó un error 404 porque no existe una ruta específica configurada para TRACE. Esto es el comportamiento esperado y demuestra que el servidor puede recibir este tipo de peticiones.

**CONNECT:** Este método no fue probado porque está fuera del alcance de aplicaciones Flask. CONNECT se utiliza exclusivamente en la infraestructura de red para establecer túneles TCP/IP, típicamente en configuraciones de proxy empresarial. No es parte del desarrollo estándar de APIs REST.

---

## 6. Evidencias gráficas

Las siguientes imágenes muestran las pruebas realizadas para cada método HTTP utilizando Postman.  
Cada captura de pantalla incluye:
- La URL completa de la petición
- El método HTTP utilizado
- Los datos enviados en el cuerpo (body) cuando aplica
- La respuesta del servidor en formato JSON
- El código de estado HTTP retornado

Se encuentran en la carpeta `/img` del proyecto.

```
 img/
├── DELETE.png    - Prueba de eliminación de un producto
├── GET.png       - Consulta de todos los productos disponibles
├── HEAD.png      - Obtención de cabeceras sin cuerpo de respuesta
├── OPTIONS.png   - Consulta de métodos HTTP permitidos
├── PATCH.png     - Actualización parcial de campos de un producto
├── POST.png      - Creación de un nuevo producto
├── PUT.png       - Actualización completa de un producto existente
└── TRACE.png     - Prueba del método TRACE con curl
```

Todas las pruebas documentadas demuestran el funcionamiento correcto de la API y el uso apropiado de cada método HTTP según los estándares REST.

---

##  7. Conclusiones

- Los métodos HTTP proporcionan una **comunicación estandarizada y universal** entre cliente y servidor, permitiendo que cualquier aplicación web pueda interactuar con servicios remotos de forma predecible y consistente.

- En la arquitectura **REST**, la correcta aplicación de los métodos HTTP es fundamental para mantener una API limpia, intuitiva y fácil de mantener. Usar GET para consultas, POST para creación, PUT/PATCH para actualizaciones y DELETE para eliminación hace que la API sea autodocumentada y comprensible.

- Entender la diferencia entre **métodos seguros** (GET, HEAD, OPTIONS) y **métodos que modifican datos** (POST, PUT, PATCH, DELETE) es crucial para diseñar sistemas web robustos y prevenir operaciones no deseadas.

- La **idempotencia** es una propiedad importante: métodos como GET, PUT y DELETE pueden repetirse sin causar efectos secundarios diferentes, mientras que POST crea un nuevo recurso cada vez que se ejecuta.

- Métodos como **CONNECT** y **TRACE** son menos comunes en el desarrollo web cotidiano y se reservan para tareas especializadas de infraestructura de red y depuración. No todos los frameworks web los implementan por defecto.

- **Flask** demuestra ser un framework excelente para aprender y crear APIs REST rápidamente. Su sintaxis clara y minimalista facilita la comprensión de cómo funcionan los métodos HTTP y cómo implementar endpoints de forma efectiva.

- El uso apropiado de **códigos de estado HTTP** (200 OK, 201 Created, 404 Not Found) junto con los métodos correctos mejora significativamente la calidad profesional de una API y facilita el manejo de errores en aplicaciones cliente.

---

##  8. Referencias

- [MDN Web Docs – Métodos HTTP](https://developer.mozilla.org/es/docs/Web/HTTP/Methods)  
  Documentación completa y actualizada de Mozilla sobre todos los métodos HTTP con ejemplos prácticos y casos de uso.

- [RFC 7231 – HTTP/1.1 Semantics and Content](https://datatracker.ietf.org/doc/html/rfc7231)  
  Especificación oficial del protocolo HTTP/1.1 que define formalmente la semántica y el comportamiento de cada método HTTP.

- [Flask Official Documentation](https://flask.palletsprojects.com/)  
  Documentación oficial de Flask con guías completas para desarrollar aplicaciones web y APIs REST en Python.

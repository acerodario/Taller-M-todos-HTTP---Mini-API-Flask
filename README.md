#  Taller 1 – Métodos HTTP  
**Materia:** Construcción de Elementos de Software Web III  
**Estudiante:** *leon Dario Acero Zapata*  
**Fecha de entrega:** 
**Porcentaje:** 30%  

---

##  Objetivo
Realizar una investigación y práctica completa sobre los métodos HTTP, explicando su función, aplicabilidad dentro de la arquitectura web y mostrando un ejemplo funcional mediante una API REST desarrollada en Flask (Python).

---

##  1. ¿Qué son los métodos HTTP?
Los **métodos HTTP** son las acciones que un cliente (navegador o aplicación) puede solicitar a un servidor web.  
Cada método define una **intención específica**, como obtener, crear, actualizar o eliminar recursos.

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

---

##  3. Relación con la arquitectura web

- En **REST (Representational State Transfer)**, cada método HTTP representa una **operación CRUD**:
  - **GET → Read**
  - **POST → Create**
  - **PUT / PATCH → Update**
  - **DELETE → Delete**
- REST utiliza URLs claras y métodos estándar para mantener una arquitectura limpia y escalable.
- En **SOAP**, las acciones se definen en un cuerpo XML, mientras que en REST se usan los métodos HTTP directamente.
- En **GraphQL**, en cambio, se usa principalmente **POST** con un único endpoint.

---

##  4. Ejemplo práctico: API REST con Flask

Se desarrolló una pequeña API en Python usando **Flask** para gestionar productos.  
Permite realizar todas las operaciones CRUD y probar los diferentes métodos HTTP.

###  Código principal (`app.py`)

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

---

##  5. Pruebas realizadas

Se realizaron pruebas en **Postman** y **curl** para validar el funcionamiento de cada método.

| Método | Resultado esperado | Estado |
|:-------|:--------------------|:-------:|
| GET | Lista todos los productos | Completo |
| POST | Crea un nuevo producto | Completo |
| PUT | Reemplaza el producto por ID | Completo |
| PATCH | Modifica parcialmente un producto | Completo |
| DELETE | Elimina un producto | Completo |
| OPTIONS | Muestra métodos permitidos | Completo |
| HEAD | Solo cabeceras sin cuerpo | Completo |
| TRACE | Probado con `curl`; Flask recibió el método correctamente, devolviendo 404 al no existir la ruta| Completo |
| CONNECT | Solo disponible mediante proxy (no en Flask) | Incompleto |

---

## 🖼️ 6. Evidencias gráficas

Las siguientes imágenes muestran las pruebas realizadas para cada método HTTP.  
Se encuentran en la carpeta `/img` del proyecto.

```
 img/
├── DELETE.png
├── GET.png
├── HEAD.png
├── OPTIONS.png
├── PATCH.png
├── POST.png
├── PUT.png
└── TRACE.png
```

---

##  7. Conclusiones

- Los métodos HTTP permiten una **comunicación estandarizada** entre cliente y servidor.
- En la arquitectura **REST**, su correcta aplicación es clave para mantener una API limpia y entendible.
- Métodos como **CONNECT** y **TRACE** son menos comunes y se reservan para tareas de red y depuración.
- Flask facilita la creación de endpoints y pruebas rápidas de todos los métodos.

---

##  8. Referencias

- [MDN Web Docs – Métodos HTTP](https://developer.mozilla.org/es/docs/Web/HTTP/Methods)
- [RFC 7231 – HTTP/1.1 Semantics and Content](https://datatracker.ietf.org/doc/html/rfc7231)
- [Flask Official Documentation](https://flask.palletsprojects.com/)

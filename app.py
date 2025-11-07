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

import sqlite3
import random
import os

# Crear carpeta sql si no existe
os.makedirs("../sql", exist_ok=True)

# Configuración para reproducibilidad
random.seed(42)

# Ruta de la base de datos SQLite
ruta_db = "../sql/tienda_ventas.db"

# Datos base para generar productos
nombres_base = [
    "Arroz", "Aceite", "Leche", "Pan integral", "Atún en lata",
    "Azúcar", "Queso fresco", "Fideos", "Yogur", "Café",
    "Harina", "Avena", "Galletas", "Mantequilla", "Huevos",
    "Jugo natural", "Cereal", "Detergente", "Jabón", "Shampoo",
    "Papel higiénico", "Sal", "Salsa de tomate", "Mayonesa", "Mostaza",
    "Chocolate", "Agua mineral", "Té", "Mermelada", "Cocoa"
]

categorias = [
    "Granos", "Abarrotes", "Lácteos", "Panadería", "Enlatados",
    "Bebidas", "Limpieza", "Cuidado personal"
]

presentaciones = [
    "250g", "500g", "1kg", "1L", "2L", "Unidad", "Paquete", "Caja"
]

# Generar 75 productos
productos_db = []

for i in range(1, 76):
    producto_id = f"P{i:03d}"
    nombre_producto = f"{random.choice(nombres_base)} {random.choice(presentaciones)}"
    categoria = random.choice(categorias)
    precio_unitario = round(random.uniform(0.50, 8.00), 2)

    productos_db.append((producto_id, nombre_producto, categoria, precio_unitario))

# Crear conexión a SQLite
conexion = sqlite3.connect(ruta_db)
cursor = conexion.cursor()

# Eliminar tabla si existe
cursor.execute("DROP TABLE IF EXISTS productos")

# Crear tabla productos
cursor.execute("""
CREATE TABLE productos (
    producto_id TEXT PRIMARY KEY,
    nombre_producto TEXT NOT NULL,
    categoria TEXT NOT NULL,
    precio_unitario REAL NOT NULL
)
""")

# Insertar productos
cursor.executemany("""
INSERT INTO productos (producto_id, nombre_producto, categoria, precio_unitario)
VALUES (?, ?, ?, ?)
""", productos_db)

# Guardar cambios
conexion.commit()
conexion.close()

print("Base de datos SQLite creada correctamente.")
print("Archivo generado:", ruta_db)
print("Cantidad de productos insertados:", len(productos_db))
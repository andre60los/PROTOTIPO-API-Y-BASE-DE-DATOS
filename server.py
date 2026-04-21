from flask import Flask, jsonify, request
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)  # Permite peticiones desde el dashboard HTML

# ───────────────────────────────────────────
#  Conexión a base de datos
# ───────────────────────────────────────────
def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="megalos1.",
        database="proveedores_db"   # <-- cambia al nombre real de tu BD
    )


# ═══════════════════════════════════════════
#  PARTE I – CRUD completo para /proveedores
# ═══════════════════════════════════════════

# ─── READ (SELECT ALL) ───────────────────
@app.route("/proveedores", methods=["GET"])
def obtener_proveedores():
    """Retorna todos los proveedores."""
    try:
        conexion = conectar()
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM proveedores")
        datos = cursor.fetchall()
        return jsonify({"ok": True, "data": datos}), 200
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 500
    finally:
        cursor.close()
        conexion.close()


# ─── READ (SELECT ONE) ───────────────────
@app.route("/proveedores/<int:id>", methods=["GET"])
def obtener_proveedor(id):
    """Retorna un proveedor por su ID."""
    try:
        conexion = conectar()
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM proveedores WHERE id_proveedor = %s", (id,))
        dato = cursor.fetchone()
        if dato is None:
            return jsonify({"ok": False, "error": "Proveedor no encontrado"}), 404
        return jsonify({"ok": True, "data": dato}), 200
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 500
    finally:
        cursor.close()
        conexion.close()


# ─── CREATE (INSERT) ─────────────────────
@app.route("/proveedores", methods=["POST"])
def insertar_proveedor():
    """Inserta un nuevo proveedor.
    Body JSON esperado:
    {
        "nombre":    "Proveedor XYZ",
        "contacto":  "Juan Pérez",
        "telefono":  "8888-9999",
        "email":     "juan@xyz.com",
        "direccion": "San José, Costa Rica"
    }
    """
    try:
        body = request.get_json(force=True)

        nombre    = body.get("nombre")
        contacto  = body.get("contacto")
        telefono  = body.get("telefono")
        email     = body.get("email")
        direccion = body.get("direccion")

        if not nombre:
            return jsonify({"ok": False, "error": "El campo 'nombre' es obligatorio"}), 400

        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute(
            """INSERT INTO proveedores (nombre, contacto, telefono, email, direccion)
               VALUES (%s, %s, %s, %s, %s)""",
            (nombre, contacto, telefono, email, direccion)
        )
        conexion.commit()
        nuevo_id = cursor.lastrowid
        return jsonify({"ok": True, "mensaje": "Proveedor creado", "id_proveedor": nuevo_id}), 201
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 500
    finally:
        cursor.close()
        conexion.close()


# ─── UPDATE (EDIT) ───────────────────────
@app.route("/proveedores/<int:id>", methods=["PUT"])
def actualizar_proveedor(id):
    """Actualiza un proveedor existente.
    Body JSON (envía solo los campos que deseas cambiar):
    {
        "nombre":    "Nuevo nombre",
        "contacto":  "Nueva persona",
        "telefono":  "7777-0000",
        "email":     "nuevo@email.com",
        "direccion": "Nueva dirección"
    }
    """
    try:
        body = request.get_json(force=True)

        # Verificar que el proveedor existe
        conexion = conectar()
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM proveedores WHERE id_proveedor = %s", (id,))
        actual = cursor.fetchone()
        if actual is None:
            return jsonify({"ok": False, "error": "Proveedor no encontrado"}), 404

        # Mezclar valores: si no se envía un campo, se conserva el actual
        nombre    = body.get("nombre",    actual["nombre"])
        contacto  = body.get("contacto",  actual["contacto"])
        telefono  = body.get("telefono",  actual["telefono"])
        email     = body.get("email",     actual["email"])
        direccion = body.get("direccion", actual["direccion"])

        cursor.execute(
            """UPDATE proveedores
               SET nombre=%s, contacto=%s, telefono=%s, email=%s, direccion=%s
               WHERE id_proveedor=%s""",
            (nombre, contacto, telefono, email, direccion, id)
        )
        conexion.commit()
        return jsonify({"ok": True, "mensaje": f"Proveedor {id} actualizado"}), 200
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 500
    finally:
        cursor.close()
        conexion.close()


# ─── DELETE ──────────────────────────────
@app.route("/proveedores/<int:id>", methods=["DELETE"])
def eliminar_proveedor(id):
    """Elimina un proveedor por su ID."""
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT id_proveedor FROM proveedores WHERE id_proveedor = %s", (id,))
        if cursor.fetchone() is None:
            return jsonify({"ok": False, "error": "Proveedor no encontrado"}), 404

        cursor.execute("DELETE FROM proveedores WHERE id_proveedor = %s", (id,))
        conexion.commit()
        return jsonify({"ok": True, "mensaje": f"Proveedor {id} eliminado"}), 200
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 500
    finally:
        cursor.close()
        conexion.close()


# ═══════════════════════════════════════════
#  RUTA ORIGINAL (agenda) – se conserva
# ═══════════════════════════════════════════
@app.route("/agenda")
def agenda():
    try:
        conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            password="megalos1.",
            database="vainadeabogado"
        )
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("""
            SELECT
                a.nombre AS aseguradora,
                e.abogado,
                j.nombre AS juzgado,
                e.fecha,
                e.estado
            FROM expedientes e
            JOIN aseguradoras a ON e.id_aseguradora = a.id_aseguradora
            JOIN juzgados j ON e.id_juzgado = j.id_juzgado
        """)
        datos = cursor.fetchall()
        return jsonify(datos)
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 500
    finally:
        cursor.close()
        conexion.close()


# ═══════════════════════════════════════════
#  Inicio del servidor
# ═══════════════════════════════════════════
if __name__ == "__main__":
    app.run(debug=True, port=5000)
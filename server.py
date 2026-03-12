from flask import Flask, jsonify
import mysql.connector

app = Flask(__name__)

def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="megalos1.",
        database="vainadeabogado"
    )


@app.route("/agenda")
def agenda():

    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    cursor.execute("""
    SELECT
    a.nombre AS aseguradora,
    e.abogado,
    j.nombre AS juzgado,
    e.fecha,
    e.estado
    FROM expedientes e
    JOIN aseguradoras a ON e.id_aseguradora=a.id_aseguradora
    JOIN juzgados j ON e.id_juzgado=j.id_juzgado
    """)

    datos = cursor.fetchall()

    cursor.close()
    conexion.close()

    return jsonify(datos)


if __name__ == "__main__":
    app.run(debug=True)
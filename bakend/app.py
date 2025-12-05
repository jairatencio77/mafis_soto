from flask import Flask, jsonify, request
from flask_cors import CORS
import pymysql

app = Flask(__name__)
CORS(app)  # Permite que React llame sin bloqueos (CORS)

def get_connection():
    return pymysql.connect(
        host="127.0.0.1",  # Cambié a localhost, revisa si está correcto
        user="root",
        password="1234",
        database="Activos",
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor
    )

@app.route("/Activos", methods=["GET", "POST"])
def manage_activos():
    conn = get_connection()
    if request.method == 'POST':
        data = request.get_json()
        with conn.cursor() as cursor:
            SQL = "INSERT INTO activos (nombreActivo, ubicacion, estado) VALUES (%s, %s, %s)"
            cursor.execute(SQL, (data["nombreActivo"], data["ubicacion"], data["estado"]))
        conn.commit()
        conn.close()
        return jsonify({"message": "Activo creado exitosamente"})
    else:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM activos")
            rows = cursor.fetchall()
        conn.close()
        return jsonify(rows)

@app.route("/Activos/<int:id>", methods=["DELETE"])
def eliminar_activo(id):
    conn = get_connection()
    with conn.cursor() as cursor:
        cursor.execute("DELETE FROM activos WHERE id = %s", (id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Activo eliminado exitosamente"})

if __name__ == "__main__":
    app.run(debug=True)
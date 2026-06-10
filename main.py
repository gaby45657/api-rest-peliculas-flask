from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Crear base de datos
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///peliculas.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# Modelo
class Pelicula(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    genero = db.Column(db.String(50), nullable=False)
    calificacion = db.Column(db.Float, nullable=False)

    def to_dict(self):
        # formato jason de la película
        return {
            "id": self.id,
            "titulo": self.titulo,
            "genero": self.genero,
            "calificacion": self.calificacion
        }

# RUTAS

# Ruta principal
@app.route("/")
def home():
    # respondemos a través de un JSON
    return jsonify({"message": "Bienvenido al sistema de peliculas"})

# Obtener todas las películas
@app.route("/peliculas", methods=["GET"])
def get_peliculas():
    peliculas = Pelicula.query.all()
    return jsonify([pelicula.to_dict() for pelicula in peliculas])

# Obtener una película por ID
@app.route("/peliculas/<int:id>", methods=["GET"])
def get_pelicula(id):
    pelicula = Pelicula.query.get(id)

    if pelicula:
        return jsonify(pelicula.to_dict())
    else:
        return jsonify({"error": "No existe la película solicitada"}), 400

# Registrar una película
@app.route("/peliculas", methods=["POST"])
def add_pelicula():
    data = request.get_json()

    nueva_pelicula = Pelicula(
        titulo=data["titulo"],
        genero=data["genero"],
        calificacion=data["calificacion"]
    )

    db.session.add(nueva_pelicula)
    db.session.commit()

    return jsonify(nueva_pelicula.to_dict()), 201

# Actualizar una película
@app.route("/peliculas/<int:id>", methods=["PUT"])
def update_pelicula(id):
    data = request.get_json()

    pelicula = Pelicula.query.get(id)

    if pelicula:
        pelicula.titulo = data.get("titulo")
        pelicula.genero = data.get("genero")
        pelicula.calificacion = data.get("calificacion")

        db.session.commit()

        return jsonify(pelicula.to_dict())
    else:
        return jsonify({"error": "No existe la película"}), 400

# Eliminar una película
@app.route("/peliculas/<int:id>", methods=["DELETE"])
def delete_pelicula(id):
    pelicula = Pelicula.query.get(id)

    if pelicula:
        db.session.delete(pelicula)
        db.session.commit()

        return jsonify({"message": "Película eliminada"})
    else:
        return jsonify({"error": "No existe la película"}), 400

# Iniciar aplicación
if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)
from flask import Flask, render_template, request, redirect, jsonify
import os

# Aplicación mínima para servir frontend.
# No inicializamos ni abrimos bases de datos en el import para evitar errores
# durante el build en Vercel. El frontend usa `localStorage` por defecto.

app = Flask(__name__)


@app.route("/")
def index():
    # Servimos la plantilla con valores vacíos; el cliente manejará los datos.
    return render_template("index.html", transacciones=[], ingresos=0, gastos=0, balance=0)


@app.route("/datos_grafico")
def datos_grafico():
    # Endpoint ligero: si en el futuro hay una DB, aquí se agregará la lógica.
    # Por ahora devolvemos arrays vacíos y el frontend usará localStorage.
    return jsonify({"fechas": [], "balances": []})


@app.route("/agregar", methods=["POST"])
def agregar():
    # Mantenemos la ruta para compatibilidad, pero no guardamos nada en el servidor.
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)

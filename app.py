from flask import Flask, render_template, request

app = Flask(__name__)


#  menú principal
@app.route('/')
def index():
    return render_template('index.html')


# Controlador para el Ejercicio 1
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        # Extracción y casteo de datos del formulario
        nota1 = float(request.form['nota1'])
        nota2 = float(request.form['nota2'])
        nota3 = float(request.form['nota3'])
        asistencia = float(request.form['asistencia'])

        # Cálculo del promedio
        promedio = (nota1 + nota2 + nota3) / 3

        # Evaluación de condiciones
        if promedio >= 40 and asistencia >= 75:
            estado = "APROBADO"
        else:
            estado = "REPROBADO"

        # Retorno a la vista poniendo el contexto
        return render_template('ejercicio1.html', promedio=promedio, estado=estado)

    # Respuesta para la petición GET (carga inicial del formulario)
    return render_template('ejercicio1.html')


# Controlador para el Ejercicio 2 (Cálculo de Cadenas)
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        # Extracción de cadenas de texto
        nombre1 = request.form['nombre1']
        nombre2 = request.form['nombre2']
        nombre3 = request.form['nombre3']

        # búsqueda del elemento de mayor longitud
        nombres = [nombre1, nombre2, nombre3]

        nombre_mas_largo = max(nombres, key=len)
        longitud = len(nombre_mas_largo)

        return render_template('ejercicio2.html', nombre_largo=nombre_mas_largo, caracteres=longitud)

    return render_template('ejercicio2.html')


if __name__ == '__main__':
    app.run(debug=True)
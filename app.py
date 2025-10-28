#importar framework
from flask import Flask, render_template
app = Flask(__name__)
#rutas principales paginas que tenga en html
@app.route('/') #se cazan con una función
def inicio():
    return render_template('index.html')
#funcion principal validación
if __name__ == '__main__':
    app.run(debug=True)
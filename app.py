from flask import Flask, render_template

# crea el aplicativo y es el encargado de buscar las carpetas templates y static 
app = Flask(__name__)

# crea las rutas y al usuario poner raiz se iniciara la funcion home retornara la pagina 
@app.route('/')
def home():
    return render_template('index.html')


#medida de seguridad solo corre si es el propio archivo no desde la importacion 
if __name__ == '__main__':
    app.run(debug=True)

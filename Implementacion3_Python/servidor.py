from flask import Flask, render_template

app = Flask(__name__, template_folder='templates')

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    print("""
╔════════════════════════════════════════╗
║  Servidor Flask iniciado exitosamente  ║
╠════════════════════════════════════════╣
║ URL: http://localhost:5000
║                                        ║
║ Presiona Ctrl+C para detener el servidor
╚════════════════════════════════════════╝
    """)
    app.run(host='localhost', port=5000, debug=True)

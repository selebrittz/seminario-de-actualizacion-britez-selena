# 🎯 Implementación 3: Python con Servidor Flask

## Descripción

Esta implementación utiliza Flask, un framework web ligero de Python. Es la opción más versátil y escalable de las tres.

## Requisitos

- Python 3.x instalado
- pip (gestor de paquetes de Python)
- Terminal/PowerShell
- Un navegador web

## Instalación

### 1. Instalar Python

Descarga desde: https://www.python.org/downloads/

**En Windows**: Asegúrate de marcar "Add Python to PATH"

### 2. Instalar Flask

Abre PowerShell/Terminal y ejecuta:

```bash
pip install flask
```

**Verificar instalación**:

```bash
pip show flask
```

## Cómo Ejecutar

1. Abre PowerShell/Terminal en esta carpeta
2. Ejecuta:
   ```bash
   python servidor.py
   ```
3. Abre http://localhost:5000 en tu navegador
4. Presiona Ctrl+C para detener el servidor

## Estructura del Proyecto

```
Implementacion3_Python/
├── servidor.py          # Servidor Flask
└── templates/
    └── index.html       # Plantilla HTML
```

## Características Técnicas

- **Flask**: Framework web minimalista
- **Jinja2**: Motor de templates
- **Debug mode**: Recarga automática durante desarrollo
- **Rutas dinámicas**: Fácil de agregar más funcionalidades

## Código del Servidor

```python
from flask import Flask, render_template

app = Flask(__name__, template_folder='templates')

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(host='localhost', port=5000, debug=True)
```

## Cómo Funciona

1. **Inicio**: Flask crea una instancia de aplicación
2. **Rutas**: Define URL → Función que maneja la petición
3. **Templates**: Renderiza `index.html` desde carpeta `templates/`
4. **Servidor**: Escucha en localhost:5000
5. **Debug**: Recargas automáticas durante desarrollo

## Explicación de Parámetros

```python
Flask(__name__, template_folder='templates')
# __name__: Nombre del módulo actual
# template_folder: Carpeta donde están las plantillas HTML

app.run(
    host='localhost',      # Solo accesible desde local
    port=5000,             # Puerto 5000
    debug=True             # Modo debug (recarga automática)
)
```

## Ventajas

✅ Framework profesional  
✅ Muy flexible y escalable  
✅ Fácil de agregar funcionalidades  
✅ Gran comunidad y documentación  
✅ Ideal para proyectos medianos/grandes

## Desventajas

❌ Requiere instalar Flask  
❌ Más complejo que Node.js puro  
❌ Requiere Python

## Instalación de Dependencias (requirements.txt)

Para instalar todas las dependencias en una nueva máquina:

1. Crea archivo `requirements.txt`:

```
flask==2.3.0
```

2. Instala desde el archivo:

```bash
pip install -r requirements.txt
```

## Solución de Problemas

### Python no reconocido

Reinstala Python y marca "Add Python to PATH"

### Flask no está instalado

```bash
pip install flask
pip install --upgrade flask
```

### El puerto 5000 está en uso

```bash
# Encontrar el proceso
netstat -ano | findstr :5000

# Matar el proceso (reemplaza PID)
taskkill /PID 1234 /F
```

### Error: "ModuleNotFoundError: No module named 'flask'"

```bash
# Instalar Flask
pip install flask

# Verificar que está correcto
python -c "import flask; print(flask.__version__)"
```

### La carpeta `templates/` no se encuentra

Verifica que exista la carpeta `templates/` con `index.html` adentro

## Mejoras Posibles

### 1. Agregar más rutas

```python
@app.route('/api/guardar', methods=['POST'])
def guardar_texto():
    datos = request.json
    # Procesar datos
    return {'status': 'ok'}
```

### 2. Agregar base de datos

```python
from flask_sqlalchemy import SQLAlchemy
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
db = SQLAlchemy(app)
```

### 3. Agregar autenticación

```python
from flask_login import LoginManager, login_required
```

### 4. Agregar API REST

```python
from flask_restful import Api, Resource
api = Api(app)
```

## Estructura Recomendada para Proyecto Más Grande

```
my_project/
├── servidor.py
├── requirements.txt
├── templates/
│   ├── base.html
│   ├── index.html
│   └── pagina2.html
├── static/
│   ├── css/
│   │   └── estilos.css
│   └── js/
│       └── script.js
├── modelos/
│   └── __init__.py
└── rutas/
    ├── __init__.py
    └── api.py
```

## Casos de Uso

- Aplicaciones web modernas
- APIs REST
- Dashboards
- Sistemas de administración
- Prototipos rápidos
- Aplicaciones full-stack

---

Para más información, consulta el [README principal](../README.md)

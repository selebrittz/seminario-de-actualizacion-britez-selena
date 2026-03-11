# 📝 Aplicación Web Simple - Trabajo Práctico 1

Una aplicación web interactiva con tres implementaciones diferentes: **JavaScript puro**, **Node.js** y **Python**. La aplicación permite ingresar texto y alternar entre tres esquemas de color.

---

## 🎯 Características

✅ **Caja de texto**: Ingresa cualquier texto  
✅ **Ventana emergente**: Presiona `Enter` para ver el texto en un popup  
✅ **Botón de colores**: Alterna entre 3 esquemas de color:

- Blanco con texto negro
- Negro con texto blanco
- Celeste con texto rojo

---

## 📁 Estructura del Proyecto

```
trabajoPractico1/
│
├── Implementacion1_JavaScriptPuro/
│   └── index.html                  # Archivo HTML ejecutable directamente
│
├── Implementacion2_NodeJS/
│   ├── index.html                  # Archivo HTML
│   └── servidor.js                 # Servidor HTTP nativo de Node.js
│
├── Implementacion3_Python/
│   ├── servidor.py                 # Servidor Flask
│   └── templates/
│       └── index.html              # Archivo HTML
│
└── README.md                       # Este archivo
```

---

## 🚀 Cómo Ejecutar

### Implementación 1: JavaScript Puro

**Requisitos**: Solo un navegador web

**Instrucciones**:

1. Abre el archivo `Implementacion1_JavaScriptPuro/index.html` directamente en tu navegador
2. ¡Listo! La aplicación funciona sin necesidad de servidor

**Ventajas**:

- No requiere instalación
- Funciona sin conexión a internet
- Muy rápido

---

### Implementación 2: Node.js

**Requisitos**:

- Node.js instalado ([Descargar aquí](https://nodejs.org))

**Instrucciones**:

1. Abre una terminal/PowerShell en la carpeta `Implementacion2_NodeJS`
2. Ejecuta el comando:
   ```bash
   node servidor.js
   ```
3. Abre tu navegador y ve a: http://localhost:3000
4. Presiona `Ctrl+C` para detener el servidor

**Características**:

- Usa el módulo HTTP nativo de Node.js
- No requiere dependencias externas
- Servidor robusto y profesional

---

### Implementación 3: Python

**Requisitos**:

- Python 3.x instalado ([Descargar aquí](https://www.python.org))
- Flask instalado

**Instalación de dependencias**:

```bash
pip install flask
```

**Instrucciones**:

1. Abre una terminal/PowerShell en la carpeta `Implementacion3_Python`
2. Ejecuta el comando:
   ```bash
   python servidor.py
   ```
3. Abre tu navegador y ve a: http://localhost:5000
4. Presiona `Ctrl+C` para detener el servidor

**Características**:

- Usa Flask (framework web ligero)
- Estructura escalable (templates, rutas)
- Fácil de expandir con más funcionalidades

---

## 🔧 Explicación de Funcionamiento

### Frontend (JavaScript)

El archivo HTML contiene:

1. **Caja de Texto**

   ```javascript
   textInput.addEventListener("keypress", function (event) {
     if (event.key === "Enter") {
       alert("Texto ingresado:\n\n" + text);
     }
   });
   ```

2. **Cambio de Colores**
   ```javascript
   colorChangeBtn.addEventListener("click", changeColors);
   ```

   - El estado se cicla entre 3 opciones
   - Modifica `background-color`, `color` y otros estilos

### Backend

- **Node.js**: Lee archivos estáticos y los sirve con MIME types correctos
- **Python/Flask**: Renderiza templates HTML usando Jinja2

---

## 💡 Ventajas de Cada Implementación

| Característica       | JavaScript Puro | Node.js  | Python     |
| -------------------- | --------------- | -------- | ---------- |
| **Facilidad de uso** | ⭐⭐⭐⭐⭐      | ⭐⭐⭐⭐ | ⭐⭐⭐⭐   |
| **Sin dependencias** | ✅              | ✅       | ❌ (Flask) |
| **Velocidad**        | ⭐⭐⭐⭐⭐      | ⭐⭐⭐⭐ | ⭐⭐⭐     |
| **Escalabilidad**    | ❌              | ✅       | ✅         |
| **Debugging**        | ✅              | ✅       | ✅         |

---

## 🎨 Esquemas de Color

### Estado 1: Blanco / Negro

- Fondo: #f0f0f0 (gris claro)
- Texto: Negro
- Contenedor: Blanco

### Estado 2: Negro / Blanco

- Fondo: #1a1a1a (negro)
- Texto: Blanco
- Contenedor: #2d2d2d (gris oscuro)

### Estado 3: Celeste / Rojo

- Fondo: #87CEEB (celeste)
- Texto: Rojo
- Contenedor: #87CEEB

---

## 📱 Compatibilidad

- ✅ Chrome / Chromium
- ✅ Firefox
- ✅ Safari
- ✅ Edge
- ✅ Opera

---

## 🐛 Troubleshooting

### El puerto 3000 o 5000 está en uso

**Node.js**:

```bash
netstat -ano | findstr :3000
taskkill /PID <PID> /F
```

**Python**:

```bash
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### Flask no está instalado

```bash
pip install --upgrade flask
```

### El archivo HTML no carga en Node.js

Verifica que `index.html` esté en la misma carpeta que `servidor.js`

---

## 👨‍💻 Desarrollado por

Trabajo práctico de aprendizaje en desarrollo web

---

## 📄 Licencia

Este proyecto es de código abierto y libre para usar

---

## 🙏 Notas Finales

- Todas las implementaciones usan el mismo HTML/JavaScript (con pequeñas variaciones de estilos)
- Los servidores son seguros y validan las rutas
- El código está completamente comentado para fácil comprensión
- Es un excelente punto de partida para proyectos más complejos

¡Diviértete experimentando! 🚀

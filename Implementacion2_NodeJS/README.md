# 🎯 Implementación 2: Node.js con Servidor HTTP Nativo

## Descripción

Esta implementación utiliza el módulo HTTP nativo de Node.js para crear un servidor web. No requiere dependencias externas.

## Requisitos

- Node.js v12 o superior instalado
- Terminal/PowerShell
- Un navegador web

## Cómo Ejecutar

1. Abre PowerShell/Terminal en esta carpeta
2. Ejecuta:
   ```bash
   node servidor.js
   ```
3. Abre http://localhost:3000 en tu navegador
4. Presiona Ctrl+C para detener el servidor

## Estructura del Proyecto

```
Implementacion2_NodeJS/
├── servidor.js          # Servidor HTTP
└── index.html           # Página principal
```

## Características Técnicas

- **Módulo HTTP nativo**: No usa dependencias externas
- **MIME types automáticos**: Detecta tipo de contenido
- **Protección de seguridad**: Valida acceso a archivos
- **Error handling**: Maneja errores correctamente

## Código del Servidor

```javascript
const http = require("http");
const fs = require("fs");
const path = require("path");

const server = http.createServer((req, res) => {
  // Leer archivo solicitado
  const filePath = path.join(
    __dirname,
    req.url === "/" ? "/index.html" : req.url,
  );

  // Servir archivo
  fs.readFile(filePath, (err, data) => {
    if (err) {
      res.writeHead(404);
      res.end("404 Not Found");
    } else {
      res.writeHead(200, { "Content-Type": contentType });
      res.end(data);
    }
  });
});

server.listen(3000, "localhost");
```

## Cómo Funciona

1. **Cliente hace petición** → `GET /` o `GET /index.html`
2. **Servidor recibe petición** → Mapea a archivo local
3. **Valida seguridad** → Previene acceso fuera del directorio
4. **Lee archivo** → Obtiene contenido del disco
5. **Determina tipo** → Detecta `.html`, `.js`, `.css`, etc.
6. **Envía respuesta** → Con headers correctos
7. **Cliente recibe** → Renderiza HTML en navegador

## Gestión de Errores

```javascript
// Error de puerto en uso
if (err.code === "EADDRINUSE") {
  console.error("Puerto 3000 ya está en uso");
  process.exit(1);
}

// Error de archivo no encontrado
if (err.code === "ENOENT") {
  res.writeHead(404);
  res.end("404 Not Found");
}

// Error interno del servidor
res.writeHead(500);
res.end("500 Internal Server Error");
```

## MIME Types Soportados

```javascript
.html  → 'text/html'
.js    → 'application/javascript'
.css   → 'text/css'
.json  → 'application/json'
.png   → 'image/png'
.jpg   → 'image/jpeg'
.gif   → 'image/gif'
.ico   → 'image/x-icon'
```

## Ventajas

✅ Sin dependencias (puro Node.js)  
✅ Muy ligero y rápido  
✅ Control total del servidor  
✅ Fácil de entender  
✅ Escalable a aplicaciones mayores

## Desventajas

❌ Más complejo que JavaScript puro  
❌ Requiere Node.js  
❌ Requiere terminal/consola

## Solución de Problemas

### El puerto 3000 está en uso

```bash
# Encontrar el proceso
netstat -ano | findstr :3000

# Matar el proceso (reemplaza PID)
taskkill /PID 1234 /F
```

### "No se puede encontrar el módulo http"

Node.js debe estar correctamente instalado. Verifica:

```bash
node --version
```

### La página no carga

- Verifica que `index.html` esté en la misma carpeta que `servidor.js`
- Comprueba que el servidor esté ejecutándose
- Abre http://localhost:3000 (no http://127.0.0.1:3000)

## Mejoras Posibles

- Agregar soporte a rutas dinámicas
- Implementar POST requests
- Agregar API REST
- Usar Express.js para mayor funcionalidad
- Agregar base de datos

## Casos de Uso

- Desarrollo local
- Testing de aplicaciones
- APIs simples
- Servidores de archivos
- Punto de partida para aplicaciones complejas

---

Para más información, consulta el [README principal](../README.md)

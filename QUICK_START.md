# 🚀 Guía Rápida - Cómo Ejecutar

## ⚡ Opción 1: JavaScript Puro (MÁS RÁPIDO)

**Requisitos**: Solo un navegador  
**Tiempo**: 5 segundos

```
1. Abre: Implementacion1_JavaScriptPuro/index.html
2. ¡Listo!
```

---

## ⚡ Opción 2: Node.js

**Requisitos**: Node.js instalado  
**Tiempo**: 10 segundos

```powershell
cd Implementacion2_NodeJS
node servidor.js
```

Luego abre: http://localhost:3000

---

## ⚡ Opción 3: Python

**Requisitos**: Python 3 + Flask  
**Tiempo**: 20 segundos (incluyendo instalación)

**Primera vez:**

```powershell
pip install flask
```

**Ejecutar:**

```powershell
cd Implementacion3_Python
python servidor.py
```

Luego abre: http://localhost:5000

---

## 📖 Funcionalidades

✅ **Escribir texto** en la caja  
✅ **Presionar Enter** → Ver popup con el texto  
✅ **Click en botón azul** → Cambiar colores (3 opciones)

---

## 📁 Archivos Incluidos

```
trabajoPractico1/
├── README.md                                    ← Documentación completa
├── QUICK_START.md                              ← Este archivo
│
├── Implementacion1_JavaScriptPuro/
│   ├── index.html                              ← Abre esto en navegador
│   └── README.md
│
├── Implementacion2_NodeJS/
│   ├── servidor.js                             ← node servidor.js
│   ├── index.html
│   └── README.md
│
└── Implementacion3_Python/
    ├── servidor.py                             ← python servidor.py
    ├── templates/
    │   └── index.html
    └── README.md
```

---

## ❓ Preguntas Frecuentes

### ¿Cuál debería usar?

- **Solo experimentar rápido**: Opción 1
- **Aprender Node.js**: Opción 2
- **Proyecto más grande**: Opción 3

### ¿Cómo dejo de ejecutar?

Presiona `Ctrl+C` en la terminal

### ¿El puerto está ocupado?

```powershell
# Para Puerto 3000 (Node.js)
netstat -ano | findstr :3000
taskkill /PID <número> /F

# Para Puerto 5000 (Python)
netstat -ano | findstr :5000
taskkill /PID <número> /F
```

### ¿Por qué no funciona Python?

```powershell
# Instala Flask
pip install flask

# Verifica Python
python --version

# Verifica que Flask está instalado
python -c "import flask; print(flask.__version__)"
```

---

## 🎓 Lo que Aprenderás

✅ HTML/CSS/JavaScript  
✅ Servidores web  
✅ Manipulación del DOM  
✅ Event listeners  
✅ Diferencia entre cliente y servidor

---

¡Diviértete! 🎉

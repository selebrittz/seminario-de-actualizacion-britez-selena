# 🎯 Implementación 1: JavaScript Puro

## Descripción

Esta es la versión más simple y rápida de la aplicación. Se ejecuta directamente en el navegador sin necesidad de servidor web.

## Cómo Ejecutar

1. Haz doble clic en `index.html`
2. O arrastra el archivo a tu navegador
3. O haz clic derecho → "Abrir con" → Navegador

## Características Técnicas

- **Sin servidor**: Funciona 100% en el cliente
- **Sin dependencias**: Solo HTML y JavaScript vanilla
- **Sin compilación**: Código ejecutable directamente
- **Instantáneo**: Se carga al instante

## Estructura del Código

```html
<!DOCTYPE html>
<html>
  <head>
    <title>...</title>
    <style>
      /* CSS incrustado */
    </style>
  </head>
  <body>
    <textarea id="textInput"></textarea>
    <button id="colorChangeBtn">Cambiar Colores</button>

    <script>
      // Lógica JavaScript
      textInput.addEventListener("keypress", (event) => {
        if (event.key === "Enter") {
          alert(textInput.value);
        }
      });
    </script>
  </body>
</html>
```

## Funcionalidades

### 1. Mostrar Texto en Popup

```javascript
// Presionar Enter en la caja de texto
textInput.addEventListener("keypress", function (event) {
  if (event.key === "Enter") {
    event.preventDefault();
    alert("📌 Texto ingresado:\n\n" + textInput.value);
  }
});
```

### 2. Alternar Colores

```javascript
// Al hacer clic en el botón
colorChangeBtn.addEventListener("click", changeColors);

// Cicla entre 3 estados
colorState = (colorState + 1) % 3;

switch (colorState) {
  case 0: // Blanco/Negro
  case 1: // Negro/Blanco
  case 2: // Celeste/Rojo
}
```

## Ventajas

✅ Súper rápido  
✅ Sin configuración  
✅ Funciona offline  
✅ Perfecto para prototipado  
✅ Ideal para aprender JavaScript

## Desventajas

❌ No puede acceder a base de datos  
❌ Todos los datos se pierden al recargar  
❌ No hay persistencia  
❌ Limitado para aplicaciones complejas

## Casos de Uso

- Prototipos rápidos
- Herramientas simples
- Demostraciones
- Aprendizaje de JavaScript
- Aplicaciones offline

---

Para más información, consulta el [README principal](../README.md)

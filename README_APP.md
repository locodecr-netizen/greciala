# 💊 Gestor de Productos Farmacéuticos

Una aplicación web moderna para administrar productos farmacéuticos, calcular ganancias y analizar proyecciones de venta.

## ✨ Características

- **Gestión de Productos**: Crea, edita y elimina productos con nombre, precio y margen de ganancia
- **Cálculo inteligente**: Calcula cuántos productos vender para alcanzar una ganancia esperada
- **Análisis de ganancias**: Visualiza ganancias diarias, semanales y mensuales
- **Reportes detallados**: Genera reportes completos en formato visual
- **Persistencia de datos**: Guarda y carga tus productos desde archivos
- **Interfaz moderna**: Diseño atractivo y responsivo para todos los dispositivos

## 🚀 Instalación y Uso

### Requisitos
- Python 3.7+
- pip (gestor de paquetes de Python)

### Pasos

1. **Instalar dependencias**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Ejecutar la aplicación**:
   ```bash
   python3 app.py
   ```

3. **Acceder a la aplicación**:
   - Abre tu navegador web
   - Ve a `http://localhost:5000`
   - ¡Listo para usar!

## 📖 Cómo usar

### 1️⃣ Crear Productos
- Ve a la pestaña "Productos"
- Ingresa el nombre, precio y margen de ganancia
- Haz clic en "Agregar Producto"
- Puedes agregar hasta 5 productos (o más si lo necesitas)

### 2️⃣ Calcular Ventas
- Ve a la pestaña "Calcular Ventas"
- Ingresa tu ganancia esperada
- La aplicación te mostrará:
  - Cuántos productos de cada tipo vender
  - Total de productos a vender
  - Distribución equilibrada entre tipos

### 3️⃣ Generar Reportes
- Ve a la pestaña "Reporte"
- Haz clic en "Generar Reporte"
- Opcionalmente, incluye una ganancia esperada
- Visualiza estadísticas completas de tus productos

### 4️⃣ Guardar y Cargar
- Haz clic en "Guardar Productos" para persistir tus datos
- Haz clic en "Cargar Guardados" para recuperar productos anteriores

## 📁 Estructura del Proyecto

```
greciala/
├── app.py                    # Aplicación Flask (servidor)
├── farmacia.py              # Código original de consola (opcional)
├── requirements.txt         # Dependencias de Python
├── productos_guardados.json # Base de datos de productos
├── templates/
│   └── index.html          # Página principal HTML
└── static/
    ├── css/
    │   └── style.css       # Estilos CSS
    └── js/
        └── script.js       # Lógica JavaScript
```

## 🔧 Tecnologías Utilizadas

- **Backend**: Python con Flask
- **Frontend**: HTML5, CSS3, JavaScript vanilla
- **Base de datos**: JSON (almacenamiento local)
- **Diseño**: Responsive con gradientes modernos

## 💡 Ejemplos de Uso

### Ejemplo 1: Farmacia con 3 productos
```
Paracetamol:  precio $5.00, margen 30%  → ganancia $1.50/unidad
Ibuprofen:    precio $8.00, margen 25%  → ganancia $2.00/unidad
Vitamina C:   precio $3.50, margen 40%  → ganancia $1.40/unidad

Ganancia esperada: $500/día
Resultado: Vender 333 Paracetamol, 250 Ibuprofen, 357 Vitamina C
```

## 📊 Funcionalidades de Análisis

La aplicación calcula automáticamente:
- **Ganancia por unidad**: `Precio × (Margen / 100)`
- **Ganancia diaria**: Vendiendo 1 unidad de cada producto
- **Ganancia semanal**: × 7 días
- **Ganancia mensual**: × 30 días
- **Productos a vender**: Para alcanzar objetivo específico

## 🛡️ Seguridad

- Los datos se guardan localmente en tu máquina
- No se envía información a servidores externos
- Cada archivo de datos es un JSON legible

## 📝 Notas

- Los datos se guardan en `productos_guardados.json`
- Puedes borrar este archivo para comenzar de cero
- La aplicación es completamente offline una vez ejecutada

## 📧 Soporte

Para reportar problemas o sugerencias, contacta al desarrollador.

## 📄 Licencia

Este proyecto está disponible bajo licencia libre.

---

¡Disfruta gestionando tus productos farmacéuticos! 💊✨

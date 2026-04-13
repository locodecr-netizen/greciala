#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)
ARCHIVO_DATOS = "productos_guardados.json"

def guardar_productos(productos):
    """Guarda los productos en un archivo JSON."""
    try:
        with open(ARCHIVO_DATOS, 'w', encoding='utf-8') as f:
            json.dump(productos, f, indent=2, ensure_ascii=False)
        return {'exito': True, 'mensaje': 'Productos guardados exitosamente'}
    except Exception as e:
        return {'exito': False, 'mensaje': f'Error al guardar: {e}'}


def cargar_productos():
    """Carga productos desde un archivo JSON."""
    if not os.path.exists(ARCHIVO_DATOS):
        return None
    
    try:
        with open(ARCHIVO_DATOS, 'r', encoding='utf-8') as f:
            productos = json.load(f)
        return productos
    except Exception as e:
        print(f"Error al cargar: {e}")
        return None


@app.route('/')
def index():
    """Página principal."""
    return render_template('index.html')


@app.route('/api/productos', methods=['GET'])
def obtener_productos():
    """Obtiene los productos guardados."""
    productos = cargar_productos()
    if productos:
        return jsonify({'exito': True, 'productos': productos})
    else:
        return jsonify({'exito': False, 'productos': []})


@app.route('/api/productos', methods=['POST'])
def guardar_nuevo_productos():
    """Guarda nuevos productos."""
    try:
        contenido = request.get_json()
        productos = contenido.get('productos', [])
        
        # Validar y procesar productos
        productos_procesados = []
        for prod in productos:
            if not prod['nombre'] or prod['precio'] <= 0:
                return jsonify({'exito': False, 'mensaje': 'Datos inválidos'})
            
            ganancia_unitaria = prod['precio'] * (prod['margen'] / 100)
            productos_procesados.append({
                'nombre': prod['nombre'],
                'precio': float(prod['precio']),
                'margen': float(prod['margen']),
                'ganancia_unitaria': ganancia_unitaria
            })
        
        # Guardar productos
        resultado = guardar_productos(productos_procesados)
        resultado['productos'] = productos_procesados
        return jsonify(resultado)
    
    except Exception as e:
        return jsonify({'exito': False, 'mensaje': f'Error: {e}'})


@app.route('/api/calcular', methods=['POST'])
def calcular_venta():
    """Calcula los productos a vender."""
    try:
        contenido = request.get_json()
        productos = contenido.get('productos', [])
        ganancia_esperada = float(contenido.get('ganancia_esperada', 0))
        
        if ganancia_esperada <= 0:
            return jsonify({'exito': False, 'mensaje': 'Ganancia esperada inválida'})
        
        if not productos:
            return jsonify({'exito': False, 'mensaje': 'No hay productos'})
        
        # Calcular ganancia total unitaria
        gan_total = sum(prod['ganancia_unitaria'] for prod in productos)
        
        if gan_total == 0:
            return jsonify({'exito': False, 'mensaje': 'No se puede calcular con ganancia 0'})
        
        # Calcular productos a vender
        resultados = []
        total_productos = 0
        
        for prod in productos:
            productos_tipo = ganancia_esperada / prod['ganancia_unitaria']
            resultados.append({
                'nombre': prod['nombre'],
                'cantidad': round(productos_tipo, 2),
                'cantidad_aprox': int(round(productos_tipo))
            })
            total_productos += productos_tipo
        
        # Distribución equilibrada
        productos_equilibrado = ganancia_esperada / gan_total / len(productos)
        
        return jsonify({
            'exito': True,
            'ganancia_esperada': ganancia_esperada,
            'resultados': resultados,
            'total_productos': round(total_productos, 2),
            'total_aprox': int(round(total_productos)),
            'equilibrado': {
                'cantidad': round(productos_equilibrado, 2),
                'cantidad_aprox': int(round(productos_equilibrado)),
                'total': round(productos_equilibrado * len(productos), 2)
            }
        })
    
    except Exception as e:
        return jsonify({'exito': False, 'mensaje': f'Error: {e}'})


@app.route('/api/reporte', methods=['POST'])
def generar_reporte():
    """Genera un reporte."""
    try:
        contenido = request.get_json()
        productos = contenido.get('productos', [])
        ganancia_esperada = contenido.get('ganancia_esperada')
        
        if not productos:
            return jsonify({'exito': False, 'mensaje': 'No hay productos'})
        
        # Calcular totales
        total_precio = sum(prod['precio'] for prod in productos)
        gan_total_unitaria = sum(prod['ganancia_unitaria'] for prod in productos)
        
        reporte = {
            'total_productos': len(productos),
            'precio_promedio': round(total_precio / len(productos), 2),
            'ganancia_unitaria_total': round(gan_total_unitaria, 2),
            'ganancia_diaria': round(gan_total_unitaria, 2),
            'ganancia_semanal': round(gan_total_unitaria * 7, 2),
            'ganancia_mensual': round(gan_total_unitaria * 30, 2),
            'productos': productos
        }
        
        if ganancia_esperada:
            ganancia_esperada = float(ganancia_esperada)
            resultados_venta = []
            for prod in productos:
                cantidad = ganancia_esperada / prod['ganancia_unitaria']
                resultados_venta.append({
                    'nombre': prod['nombre'],
                    'cantidad': int(round(cantidad))
                })
            
            reporte['ganancia_esperada'] = ganancia_esperada
            reporte['resultados_venta'] = resultados_venta
        
        return jsonify({'exito': True, 'reporte': reporte})
    
    except Exception as e:
        return jsonify({'exito': False, 'mensaje': f'Error: {e}'})


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

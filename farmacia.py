#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import json
import os
from datetime import datetime

ARCHIVO_DATOS = "productos_guardados.json"

def guardar_productos(productos, nombre_archivo=ARCHIVO_DATOS):
    """Guarda los productos en un archivo JSON."""
    try:
        with open(nombre_archivo, 'w', encoding='utf-8') as f:
            json.dump(productos, f, indent=2, ensure_ascii=False)
        print(f"✓ Productos guardados exitosamente en '{nombre_archivo}'")
        return True
    except Exception as e:
        print(f"❌ Error al guardar: {e}")
        return False


def cargar_productos(nombre_archivo=ARCHIVO_DATOS):
    """Carga productos desde un archivo JSON."""
    if not os.path.exists(nombre_archivo):
        print(f"⚠ No hay archivo de productos guardados.")
        return None
    
    try:
        with open(nombre_archivo, 'r', encoding='utf-8') as f:
            productos = json.load(f)
        print(f"✓ Productos cargados desde '{nombre_archivo}'")
        return productos
    except Exception as e:
        print(f"❌ Error al cargar: {e}")
        return None


def crear_productos():
    """Permite crear hasta 5 productos con nombre, precio y margen de ganancia."""
    productos = []
    max_productos = 5
    
    print("\n" + "="*60)
    print("         GESTOR DE PRODUCTOS FARMACÉUTICOS")
    print("="*60)
    print(f"\nIngresa los detalles de hasta {max_productos} productos.\n")
    
    while len(productos) < max_productos:
        numero = len(productos) + 1
        print(f"\n--- Producto {numero} ---")
        
        nombre = input("Nombre del producto (o 'fin' para terminar): ").strip()
        if nombre.lower() == 'fin':
            break
        
        if not nombre:
            print("❌ El nombre no puede estar vacío.")
            continue
        
        try:
            precio = float(input("Precio del producto ($): "))
            if precio <= 0:
                print("❌ El precio debe ser mayor a 0.")
                continue
            
            margen = float(input("Margen de ganancia (%): "))
            if margen < 0:
                print("❌ El margen no puede ser negativo.")
                continue
            
            # Calcular ganancia por producto
            ganancia_unitaria = precio * (margen / 100)
            
            productos.append({
                'nombre': nombre,
                'precio': precio,
                'margen': margen,
                'ganancia_unitaria': ganancia_unitaria
            })
            
            print(f"✓ Producto '{nombre}' agregado correctamente.")
            print(f"  Ganancia por unidad: ${ganancia_unitaria:.2f}")
            
        except ValueError:
            print("❌ Ingresa valores numéricos válidos.")
            continue
    
    if not productos:
        print("\n❌ No se ingresaron productos.")
        return None
    
    return productos


def mostrar_productos(productos):
    """Muestra un resumen de los productos ingresados."""
    print("\n" + "-"*60)
    print("RESUMEN DE PRODUCTOS")
    print("-"*60)
    
    for i, prod in enumerate(productos, 1):
        print(f"\n{i}. {prod['nombre']}")
        print(f"   Precio: ${prod['precio']:.2f}")
        print(f"   Margen: {prod['margen']:.1f}%")
        print(f"   Ganancia unitaria: ${prod['ganancia_unitaria']:.2f}")


def calcular_productos_a_vender(productos):
    """Calcula cuántos productos vender para alcanzar la ganancia esperada."""
    print("\n" + "="*60)
    print("         CÁLCULO DE PRODUCTOS A VENDER")
    print("="*60)
    
    try:
        ganancia_esperada = float(input("\n¿Cuál es tu ganancia esperada ($)? "))
        if ganancia_esperada <= 0:
            print("❌ La ganancia esperada debe ser mayor a 0.")
            return
    except ValueError:
        print("❌ Ingresa un valor numérico válido.")
        return
    
    print("\n" + "-"*60)
    print("PRODUCTOS A VENDER PARA ALCANZAR LA GANANCIA")
    print("-"*60)
    print(f"\nGanancia esperada: ${ganancia_esperada:.2f}\n")
    
    total_productos = 0
    
    for prod in productos:
        # Calcular cuántos productos vender de cada tipo
        productos_tipo = ganancia_esperada / prod['ganancia_unitaria']
        total_productos += productos_tipo
        
        print(f"{prod['nombre']}:")
        print(f"  Productos a vender: {productos_tipo:.2f} unidades")
        print(f"  (Aproximadamente: {int(round(productos_tipo))} unidades)")
        print()
    
    print("-"*60)
    print(f"TOTAL DE PRODUCTOS A VENDER: {total_productos:.2f} unidades")
    print(f"(Aproximadamente: {int(round(total_productos))} unidades)")
    print("-"*60)
    
    # Mostrar alternativa de distribución equilibrada
    print("\n💡 NOTA: Lo anterior supone vender solo de cada tipo por separado.")
    print("   Si quieres distribuir equilibradamente entre todos los tipos:\n")
    
    gan_total = sum(prod['ganancia_unitaria'] for prod in productos)
    productos_equilibrado = ganancia_esperada / gan_total
    
    print(f"Productos de CADA TIPO a vender: {productos_equilibrado:.2f} unidades")
    print(f"(Aproximadamente: {int(round(productos_equilibrado))} de cada uno)")
    print(f"Total: {productos_equilibrado * len(productos):.2f} unidades")


def editar_producto(productos, indice):
    """Edita un producto existente."""
    if indice < 1 or indice > len(productos):
        print("❌ Producto no encontrado.")
        return
    
    prod = productos[indice - 1]
    print(f"\nEditando: {prod['nombre']}")
    
    campo = input("¿Qué deseas editar? (n=nombre, p=precio, m=margen): ").strip().lower()
    
    try:
        if campo == 'n':
            nombre = input("Nuevo nombre: ").strip()
            if nombre:
                prod['nombre'] = nombre
                print("✓ Nombre actualizado.")
        
        elif campo == 'p':
            precio = float(input("Nuevo precio: "))
            if precio > 0:
                prod['precio'] = precio
                prod['ganancia_unitaria'] = precio * (prod['margen'] / 100)
                print("✓ Precio actualizado.")
            else:
                print("❌ El precio debe ser mayor a 0.")
        
        elif campo == 'm':
            margen = float(input("Nuevo margen (%): "))
            if margen >= 0:
                prod['margen'] = margen
                prod['ganancia_unitaria'] = prod['precio'] * (margen / 100)
                print("✓ Margen actualizado.")
            else:
                print("❌ El margen no puede ser negativo.")
        
        else:
            print("❌ Campo no válido.")
    
    except ValueError:
        print("❌ Ingresa un valor válido.")


def eliminar_producto(productos, indice):
    """Elimina un producto."""
    if indice < 1 or indice > len(productos):
        print("❌ Producto no encontrado.")
        return
    
    nombre = productos[indice - 1]['nombre']
    confirmacion = input(f"¿Eliminar '{nombre}'? (s/n): ").strip().lower()
    
    if confirmacion == 's':
        productos.pop(indice - 1)
        print(f"✓ Producto '{nombre}' eliminado.")
    else:
        print("Operación cancelada.")


def generar_reporte(productos, ganancia_esperada=None):
    """Genera un reporte en texto."""
    reporte = "\n" + "="*60 + "\n"
    reporte += "REPORTE DE PRODUCTOS FARMACÉUTICOS\n"
    reporte += f"Generado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    reporte += "="*60 + "\n"
    
    reporte += f"\nTOTAL DE PRODUCTOS: {len(productos)}\n"
    reporte += "-"*60 + "\n"
    
    total_precio = 0
    gan_total_unitaria = 0
    
    for i, prod in enumerate(productos, 1):
        reporte += f"\n{i}. {prod['nombre']}\n"
        reporte += f"   Precio: ${prod['precio']:.2f}\n"
        reporte += f"   Margen: {prod['margen']:.1f}%\n"
        reporte += f"   Ganancia unitaria: ${prod['ganancia_unitaria']:.2f}\n"
        
        total_precio += prod['precio']
        gan_total_unitaria += prod['ganancia_unitaria']
    
    reporte += "-"*60 + "\n"
    reporte += f"\nRESUMEN TOTAL:\n"
    reporte += f"Precio promedio: ${total_precio/len(productos):.2f}\n"
    reporte += f"Ganancia unitaria total: ${gan_total_unitaria:.2f}\n"
    reporte += f"Ganancia diaria (1 und. c/producto): ${gan_total_unitaria:.2f}\n"
    reporte += f"Ganancia semanal (1 und. c/producto): ${gan_total_unitaria*7:.2f}\n"
    reporte += f"Ganancia mensual (1 und. c/producto): ${gan_total_unitaria*30:.2f}\n"
    
    if ganancia_esperada:
        reporte += "\n" + "-"*60 + "\n"
        reporte += f"ANÁLISIS PARA GANANCIA ESPERADA: ${ganancia_esperada:.2f}\n\n"
        
        for prod in productos:
            productos_tipo = ganancia_esperada / prod['ganancia_unitaria']
            reporte += f"{prod['nombre']}: {int(round(productos_tipo))} unidades\n"
        
        total_productos = ganancia_esperada / gan_total_unitaria
        reporte += f"\nTotal de productos (1 de cada): {int(round(total_productos))} unidades\n"
        
        productos_equilibrado = ganancia_esperada / gan_total_unitaria / len(productos)
        reporte += f"Distribuido equitativamente: {int(round(productos_equilibrado))} de cada tipo\n"
    
    reporte += "\n" + "="*60 + "\n"
    
    print(reporte)
    return reporte


def guardar_reporte(reporte, nombre_archivo):
    """Guarda el reporte en un archivo."""
    try:
        with open(nombre_archivo, 'w', encoding='utf-8') as f:
            f.write(reporte)
        print(f"✓ Reporte guardado en '{nombre_archivo}'")
        return True
    except Exception as e:
        print(f"❌ Error al guardar reporte: {e}")
        return False


def menu_principal():
    """Menú principal con opciones."""
    productos = None
    
    while True:
        print("\n" + "="*60)
        print("    GESTOR DE PRODUCTOS FARMACÉUTICOS".center(60))
        print("="*60)
        print("\n1. Crear nuevos productos")
        print("2. Cargar productos guardados")
        print("3. Ver productos actuales")
        print("4. Editar un producto")
        print("5. Eliminar un producto")
        print("6. Calcular productos a vender")
        print("7. Generar reporte")
        print("8. Guardar productos")
        print("9. Salir")
        
        opcion = input("\nSelecciona una opción (1-9): ").strip()
        
        if opcion == '1':
            productos = crear_productos()
        
        elif opcion == '2':
            productos = cargar_productos()
            if productos:
                mostrar_productos(productos)
        
        elif opcion == '3':
            if productos:
                mostrar_productos(productos)
            else:
                print("\n⚠ No hay productos cargados.")
        
        elif opcion == '4':
            if productos:
                mostrar_productos(productos)
                try:
                    indice = int(input("\n¿Cuál producto deseas editar? (número): "))
                    editar_producto(productos, indice)
                except ValueError:
                    print("❌ Ingresa un número válido.")
            else:
                print("\n⚠ No hay productos cargados.")
        
        elif opcion == '5':
            if productos:
                mostrar_productos(productos)
                try:
                    indice = int(input("\n¿Cuál producto deseas eliminar? (número): "))
                    eliminar_producto(productos, indice)
                except ValueError:
                    print("❌ Ingresa un número válido.")
            else:
                print("\n⚠ No hay productos cargados.")
        
        elif opcion == '6':
            if productos:
                calcular_productos_a_vender(productos)
            else:
                print("\n⚠ No hay productos cargados.")
        
        elif opcion == '7':
            if productos:
                ganancia = input("\n¿Incluir ganancia esperada en el reporte? (s/n): ").strip().lower()
                gan_esperada = None
                if ganancia == 's':
                    try:
                        gan_esperada = float(input("Ganancia esperada ($): "))
                    except ValueError:
                        print("❌ Valor inválido.")
                
                reporte = generar_reporte(productos, gan_esperada)
                
                guardar = input("\n¿Guardar reporte en archivo? (s/n): ").strip().lower()
                if guardar == 's':
                    nombre = input("Nombre del archivo [reporte.txt]: ").strip()
                    if not nombre:
                        nombre = "reporte.txt"
                    guardar_reporte(reporte, nombre)
            else:
                print("\n⚠ No hay productos cargados.")
        
        elif opcion == '8':
            if productos:
                nombre = input("Nombre del archivo [productos_guardados.json]: ").strip()
                if not nombre:
                    nombre = ARCHIVO_DATOS
                guardar_productos(productos, nombre)
            else:
                print("\n⚠ No hay productos para guardar.")
        
        elif opcion == '9':
            print("\n✓ ¡Gracias por usar el Gestor de Productos Farmacéuticos!")
            break
        
        else:
            print("\n❌ Opción no válida. Intenta de nuevo.")


if __name__ == "__main__":
    menu_principal()

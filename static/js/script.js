// Variables globales
let productos = [];
let productoEditando = null;

// DOM Elements
const formProducto = document.getElementById('formProducto');
const listadoProductos = document.getElementById('listadoProductos');
const btnCargar = document.getElementById('btnCargar');
const btnGuardar = document.getElementById('btnGuardar');
const btnLimpiar = document.getElementById('btnLimpiar');
const btnCalcular = document.getElementById('btnCalcular');
const gananciaEsperada = document.getElementById('gananciaEsperada');
const resultadoCalculo = document.getElementById('resultadoCalculo');
const detalleCalculo = document.getElementById('detalleCalculo');
const include_ganancia = document.getElementById('incluirGanancia');
const gananciaExpectativaDiv = document.getElementById('gananciaExpectativaDiv');
const gananciaExpectativa = document.getElementById('gananciaExpectativa');
const btnGenerar = document.getElementById('btnGenerar');
const contenidoReporte = document.getElementById('contenidoReporte');
const detalleReporte = document.getElementById('detalleReporte');
const modalEditar = document.getElementById('modalEditar');
const formEditar = document.getElementById('formEditar');
const closeBtn = document.querySelector('.close');

// Event Listeners
formProducto.addEventListener('submit', agregarProducto);
btnCargar.addEventListener('click', cargarProductos);
btnGuardar.addEventListener('click', guardarProductos);
btnLimpiar.addEventListener('click', limpiarProductos);
btnCalcular.addEventListener('click', calcularProductosVenta);
include_ganancia.addEventListener('change', () => {
    gananciaExpectativaDiv.style.display = include_ganancia.checked ? 'block' : 'none';
});
btnGenerar.addEventListener('click', generarReporte);
closeBtn.addEventListener('click', cerrarModal);
formEditar.addEventListener('submit', guardarEdicion);

// Cambio de pestañas
document.querySelectorAll('.tab-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        cambiarPestana(btn.dataset.tab);
    });
});

// ====== FUNCIONES ======

function cambiarPestana(nombrePestana) {
    // Ocultar todas las secciones
    document.querySelectorAll('.tab-content').forEach(el => {
        el.classList.remove('active');
    });
    
    // Desactivar todos los botones
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    
    // Mostrar la sección seleccionada
    document.getElementById(nombrePestana).classList.add('active');
    
    // Activar el botón correspondiente
    document.querySelector(`[data-tab="${nombrePestana}"]`).classList.add('active');
}

function agregarProducto(e) {
    e.preventDefault();
    
    const nombre = document.getElementById('nombre').value.trim();
    const precio = parseFloat(document.getElementById('precio').value);
    const margen = parseFloat(document.getElementById('margen').value);
    
    // Validación
    if (!nombre || precio <= 0 || margen < 0) {
        alert('Por favor ingresa datos válidos');
        return;
    }
    
    // Calcular ganancia unitaria
    const ganancia_unitaria = precio * (margen / 100);
    
    // Agregar a la lista
    productos.push({
        nombre: nombre,
        precio: precio,
        margen: margen,
        ganancia_unitaria: ganancia_unitaria
    });
    
    // Limpiar formulario
    formProducto.reset();
    document.getElementById('nombre').focus();
    
    // Actualizar pantalla
    actualizarListadoProductos();
}

function actualizarListadoProductos() {
    if (productos.length === 0) {
        listadoProductos.innerHTML = '<p class="empty-state">No hay productos agregados aún</p>';
        btnGuardar.style.display = 'none';
        btnLimpiar.style.display = 'none';
        return;
    }
    
    btnGuardar.style.display = 'block';
    btnLimpiar.style.display = 'block';
    
    listadoProductos.innerHTML = productos.map((prod, index) => `
        <div class="producto-card">
            <h4>${prod.nombre}</h4>
            <div class="producto-info">
                <label>Precio:</label>
                <span>$${prod.precio.toFixed(2)}</span>
            </div>
            <div class="producto-info">
                <label>Margen:</label>
                <span>${prod.margen.toFixed(1)}%</span>
            </div>
            <div class="producto-info">
                <label>Ganancia Unit.:</label>
                <span>$${prod.ganancia_unitaria.toFixed(2)}</span>
            </div>
            <div class="producto-actions">
                <button class="btn-edit" onclick="abrirModalEdicion(${index})">✏️ Editar</button>
                <button class="btn-delete" onclick="eliminarProducto(${index})">🗑️ Eliminar</button>
            </div>
        </div>
    `).join('');
}

function eliminarProducto(index) {
    if (confirm('¿Estás seguro de que deseas eliminar este producto?')) {
        productos.splice(index, 1);
        actualizarListadoProductos();
    }
}

function abrirModalEdicion(index) {
    productoEditando = index;
    const prod = productos[index];
    
    document.getElementById('editNombre').value = prod.nombre;
    document.getElementById('editPrecio').value = prod.precio;
    document.getElementById('editMargen').value = prod.margen;
    
    modalEditar.style.display = 'block';
}

function cerrarModal() {
    modalEditar.style.display = 'none';
    productoEditando = null;
}

function guardarEdicion(e) {
    e.preventDefault();
    
    if (productoEditando === null) return;
    
    const nombre = document.getElementById('editNombre').value.trim();
    const precio = parseFloat(document.getElementById('editPrecio').value);
    const margen = parseFloat(document.getElementById('editMargen').value);
    
    if (!nombre || precio <= 0 || margen < 0) {
        alert('Por favor ingresa datos válidos');
        return;
    }
    
    productos[productoEditando] = {
        nombre: nombre,
        precio: precio,
        margen: margen,
        ganancia_unitaria: precio * (margen / 100)
    };
    
    actualizarListadoProductos();
    cerrarModal();
}

function guardarProductos() {
    if (productos.length === 0) {
        alert('No hay productos para guardar');
        return;
    }
    
    fetch('/api/productos', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ productos: productos })
    })
    .then(response => response.json())
    .then(data => {
        if (data.exito) {
            alert('✓ Productos guardados exitosamente');
        } else {
            alert('❌ Error: ' + data.mensaje);
        }
    });
}

function cargarProductos() {
    fetch('/api/productos')
    .then(response => response.json())
    .then(data => {
        if (data.exito && data.productos.length > 0) {
            productos = data.productos;
            actualizarListadoProductos();
            cambiarPestana('productos');
            alert('✓ Productos cargados exitosamente');
        } else {
            alert('⚠️ No hay productos guardados');
        }
    })
    .catch(error => {
        alert('Error al cargar: ' + error);
    });
}

function limpiarProductos() {
    if (confirm('¿Estás seguro de que deseas eliminar todos los productos?')) {
        productos = [];
        actualizarListadoProductos();
    }
}

function calcularProductosVenta() {
    if (productos.length === 0) {
        alert('Debes agregar productos primero');
        return;
    }
    
    const ganancia = parseFloat(gananciaEsperada.value);
    if (ganancia <= 0) {
        alert('Ingresa una ganancia válida');
        return;
    }
    
    fetch('/api/calcular', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            productos: productos,
            ganancia_esperada: ganancia
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.exito) {
            mostrarResultadosCalculo(data);
            resultadoCalculo.style.display = 'block';
        } else {
            alert('Error: ' + data.mensaje);
        }
    });
}

function mostrarResultadosCalculo(data) {
    let html = '<h3>📊 Resultados</h3>';
    html += `<p><strong>Ganancia Esperada:</strong> $${data.ganancia_esperada.toFixed(2)}</p>`;
    html += '<h4 style="margin-top: 20px;">Productos a vender (por tipo):</h4>';
    
    data.resultados.forEach(resultado => {
        html += `
            <div class="resultado-item">
                <h4>${resultado.nombre}</h4>
                <div class="resultado-linea">
                    <span class="label">Cantidad exacta:</span>
                    <span class="valor">${resultado.cantidad.toFixed(2)} unidades</span>
                </div>
                <div class="resultado-linea">
                    <span class="label">Aproximadamente:</span>
                    <span class="valor">${resultado.cantidad_aprox} unidades</span>
                </div>
            </div>
        `;
    });
    
    html += `
        <div class="total-grande">
            <h3>Total: ${data.total_aprox} unidades</h3>
            <p>(${data.total_productos.toFixed(2)} exactas)</p>
        </div>
    `;
    
    html += '<h4 style="margin-top: 20px;">💡 Distribución Equilibrada:</h4>';
    html += `
        <div class="resultado-item">
            <p><strong>${data.equilibrado.cantidad_aprox} unidades de cada producto</strong></p>
            <p>Total: ${data.equilibrado.total.toFixed(2)} unidades</p>
        </div>
    `;
    
    detalleCalculo.innerHTML = html;
}

function generarReporte() {
    if (productos.length === 0) {
        alert('Debes agregar productos primero');
        return;
    }
    
    let ganancia = null;
    if (include_ganancia.checked) {
        ganancia = parseFloat(gananciaExpectativa.value);
        if (ganancia <= 0) {
            alert('Ingresa una ganancia válida');
            return;
        }
    }
    
    fetch('/api/reporte', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            productos: productos,
            ganancia_esperada: ganancia
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.exito) {
            mostrarReporte(data.reporte);
            contenidoReporte.style.display = 'block';
        } else {
            alert('Error: ' + data.mensaje);
        }
    });
}

function mostrarReporte(reporte) {
    let html = `
        <table style="width: 100%; border-collapse: collapse; margin-bottom: 20px;">
            <thead>
                <tr style="background: #f8f9fa; border-bottom: 2px solid #e9ecef;">
                    <th style="text-align: left; padding: 10px;">Producto</th>
                    <th style="text-align: right; padding: 10px;">Precio</th>
                    <th style="text-align: right; padding: 10px;">Margen</th>
                    <th style="text-align: right; padding: 10px;">Ganancia Unit.</th>
                </tr>
            </thead>
            <tbody>
    `;
    
    reporte.productos.forEach(prod => {
        html += `
            <tr style="border-bottom: 1px solid #e9ecef;">
                <td style="padding: 10px;">${prod.nombre}</td>
                <td style="text-align: right; padding: 10px;">$${prod.precio.toFixed(2)}</td>
                <td style="text-align: right; padding: 10px;">${prod.margen.toFixed(1)}%</td>
                <td style="text-align: right; padding: 10px;">$${prod.ganancia_unitaria.toFixed(2)}</td>
            </tr>
        `;
    });
    
    html += `
        </tbody>
        </table>
    `;
    
    html += `
        <div class="resultado-item">
            <h4>📈 Resumen Financiero</h4>
            <div class="resultado-linea">
                <span class="label">Total de productos:</span>
                <span class="valor">${reporte.total_productos}</span>
            </div>
            <div class="resultado-linea">
                <span class="label">Precio promedio:</span>
                <span class="valor">$${reporte.precio_promedio.toFixed(2)}</span>
            </div>
            <div class="resultado-linea">
                <span class="label">Ganancia unitaria total:</span>
                <span class="valor">$${reporte.ganancia_unitaria_total.toFixed(2)}</span>
            </div>
            <div class="resultado-linea">
                <span class="label">Ganancia diaria (1 unidad c/tipo):</span>
                <span class="valor">$${reporte.ganancia_diaria.toFixed(2)}</span>
            </div>
            <div class="resultado-linea">
                <span class="label">Ganancia semanal (1 unidad c/tipo):</span>
                <span class="valor">$${reporte.ganancia_semanal.toFixed(2)}</span>
            </div>
            <div class="resultado-linea">
                <span class="label">Ganancia mensual (1 unidad c/tipo):</span>
                <span class="valor">$${reporte.ganancia_mensual.toFixed(2)}</span>
            </div>
        </div>
    `;
    
    if (reporte.ganancia_esperada) {
        html += `
            <div class="resultado-item" style="margin-top: 20px; border-left-color: #28a745;">
                <h4>🎯 Análisis de Ganancia Esperada</h4>
                <p><strong>Ganancia objetivo:</strong> $${reporte.ganancia_esperada.toFixed(2)}</p>
        `;
        
        reporte.resultados_venta.forEach(resultado => {
            html += `
                <div class="resultado-linea">
                    <span class="label">${resultado.nombre}:</span>
                    <span class="valor">${resultado.cantidad} unidades</span>
                </div>
            `;
        });
        
        html += '</div>';
    }
    
    detalleReporte.innerHTML = html;
}

// Cerrar modal cuando se hace click fuera
window.addEventListener('click', (event) => {
    if (event.target === modalEditar) {
        cerrarModal();
    }
});

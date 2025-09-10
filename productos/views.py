from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from .models import Producto, Proveedor
from .forms import ProductoForm, ProveedorForm

# ---------- Productos ----------
def producto_list(request):
    q = request.GET.get('q', '')
    proveedor_id = request.GET.get('proveedor', '')

    productos = Producto.objects.all().select_related('proveedor')
    if q:
        productos = productos.filter(
            Q(nombre__icontains=q) | Q(proveedor__nombre__icontains=q)
        )
    if proveedor_id:
        productos = productos.filter(proveedor_id=proveedor_id)

    proveedores = Proveedor.objects.all()
    return render(request, 'productos/producto_list.html', {
        'productos': productos,
        'q': q,
        'proveedores': proveedores,
        'proveedor_id': proveedor_id
    })

def producto_create(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('productos:producto_list')
    else:
        form = ProductoForm()
    return render(request, 'productos/producto_form.html', {'form': form, 'crear': True})

def producto_edit(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()
            return redirect('productos:producto_list')
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'productos/producto_form.html', {'form': form, 'crear': False})

def producto_delete(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        producto.delete()
        return redirect('productos:producto_list')
    return render(request, 'productos/producto_confirm_delete.html', {'producto': producto})

# ---------- Proveedores ----------
def proveedor_list(request):
    proveedores = Proveedor.objects.all()
    return render(request, 'productos/proveedor_list.html', {'proveedores': proveedores})

def proveedor_create(request):
    if request.method == 'POST':
        form = ProveedorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('productos:proveedor_list')
    else:
        form = ProveedorForm()
    return render(request, 'productos/proveedor_form.html', {'form': form, 'crear': True})

def proveedor_edit(request, pk):
    proveedor = get_object_or_404(Proveedor, pk=pk)
    if request.method == 'POST':
        form = ProveedorForm(request.POST, instance=proveedor)
        if form.is_valid():
            form.save()
            return redirect('productos:proveedor_list')
    else:
        form = ProveedorForm(instance=proveedor)
    return render(request, 'productos/proveedor_form.html', {'form': form, 'crear': False})

def proveedor_delete(request, pk):
    proveedor = get_object_or_404(Proveedor, pk=pk)
    if request.method == 'POST':
        proveedor.delete()
        return redirect('productos:proveedor_list')
    return render(request, 'productos/proveedor_confirm_delete.html', {'proveedor': proveedor})

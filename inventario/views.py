from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Producto, Cliente
from .forms import ProductoForm, ClienteForm

@login_required
def catalogo(request):
    query = request.GET.get('q', '')
    if query:
        productos = Producto.objects.filter(
            Q(nombre__icontains=query) |
            Q(codigo_barras__icontains=query) |
            Q(categoria__nombre__icontains=query)
        )
    else:
        productos = Producto.objects.all()
    return render(request, 'inventario/catalogo.html', {'productos': productos, 'query': query})

@login_required
def nuevo_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            producto = form.save()
            messages.success(request, f'¡Producto {producto.nombre} registrado correctamente!')
            return redirect('catalogo')
    else:
        form = ProductoForm()
    return render(request, 'inventario/nuevo_producto.html', {'form': form})

@login_required
def clientes(request):
    lista_clientes = Cliente.objects.all()
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Cliente registrado correctamente!')
            return redirect('clientes')
    else:
        form = ClienteForm()
    return render(request, 'inventario/clientes.html', {'clientes': lista_clientes, 'form': form})
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Equipo, Mantenimiento, Red
from .forms import EquipoForm, MantenimientoForm, RedForm

# Vistas para Equipos
@login_required
def lista_equipos(request):
    equipos = Equipo.objects.all()
    return render(request, 'inventario_equipos/equipo_list.html', {'equipos': equipos})

@login_required
def crear_equipo(request):
    if request.method == 'POST':
        form = EquipoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Equipo creado exitosamente.')
            return redirect('lista_equipos')
    else:
        form = EquipoForm()
    return render(request, 'inventario_equipos/equipo_form.html', {'form': form, 'titulo': 'Crear Equipo'})

@login_required
def editar_equipo(request, pk):
    equipo = get_object_or_404(Equipo, pk=pk)
    if request.method == 'POST':
        form = EquipoForm(request.POST, instance=equipo)
        if form.is_valid():
            form.save()
            messages.success(request, 'Equipo actualizado exitosamente.')
            return redirect('lista_equipos')
    else:
        form = EquipoForm(instance=equipo)
    return render(request, 'inventario_equipos/equipo_form.html', {'form': form, 'titulo': 'Editar Equipo'})

@login_required
def eliminar_equipo(request, pk):
    equipo = get_object_or_404(Equipo, pk=pk)
    if request.method == 'POST':
        equipo.delete()
        messages.success(request, 'Equipo eliminado exitosamente.')
        return redirect('lista_equipos')
    return render(request, 'inventario_equipos/equipo_confirm_delete.html', {'equipo': equipo})

# Vistas para Mantenimientos
@login_required
def lista_mantenimientos(request):
    mantenimientos = Mantenimiento.objects.all()
    return render(request, 'inventario_equipos/mantenimiento_list.html', {'mantenimientos': mantenimientos})

@login_required
def crear_mantenimiento(request):
    if request.method == 'POST':
        form = MantenimientoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Mantenimiento creado exitosamente.')
            return redirect('lista_mantenimientos')
    else:
        form = MantenimientoForm()
    return render(request, 'inventario_equipos/mantenimiento_form.html', {'form': form, 'titulo': 'Crear Mantenimiento'})

@login_required
def editar_mantenimiento(request, pk):
    mantenimiento = get_object_or_404(Mantenimiento, pk=pk)
    if request.method == 'POST':
        form = MantenimientoForm(request.POST, instance=mantenimiento)
        if form.is_valid():
            form.save()
            messages.success(request, 'Mantenimiento actualizado exitosamente.')
            return redirect('lista_mantenimientos')
    else:
        form = MantenimientoForm(instance=mantenimiento)
    return render(request, 'inventario_equipos/mantenimiento_form.html', {'form': form, 'titulo': 'Editar Mantenimiento'})

@login_required
def eliminar_mantenimiento(request, pk):
    mantenimiento = get_object_or_404(Mantenimiento, pk=pk)
    if request.method == 'POST':
        mantenimiento.delete()
        messages.success(request, 'Mantenimiento eliminado exitosamente.')
        return redirect('lista_mantenimientos')
    return render(request, 'inventario_equipos/mantenimiento_confirm_delete.html', {'mantenimiento': mantenimiento})

# Vistas para Redes
@login_required
def lista_redes(request):
    redes = Red.objects.all()
    return render(request, 'inventario_equipos/red_list.html', {'redes': redes})

@login_required
def crear_red(request):
    if request.method == 'POST':
        form = RedForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Red creada exitosamente.')
            return redirect('lista_redes')
    else:
        form = RedForm()
    return render(request, 'inventario_equipos/red_form.html', {'form': form, 'titulo': 'Crear Red'})

@login_required
def editar_red(request, pk):
    red = get_object_or_404(Red, pk=pk)
    if request.method == 'POST':
        form = RedForm(request.POST, instance=red)
        if form.is_valid():
            form.save()
            messages.success(request, 'Red actualizada exitosamente.')
            return redirect('lista_redes')
    else:
        form = RedForm(instance=red)
    return render(request, 'inventario_equipos/red_form.html', {'form': form, 'titulo': 'Editar Red'})

@login_required
def eliminar_red(request, pk):
    red = get_object_or_404(Red, pk=pk)
    if request.method == 'POST':
        red.delete()
        messages.success(request, 'Red eliminada exitosamente.')
        return redirect('lista_redes')
    return render(request, 'inventario_equipos/red_confirm_delete.html', {'red': red})
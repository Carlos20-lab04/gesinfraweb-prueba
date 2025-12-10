from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import RequisitoAccesibilidad, EvaluacionAccesibilidad, EvaluacionRequisito
from .forms import RequisitoAccesibilidadForm, EvaluacionAccesibilidadForm, EvaluacionRequisitoForm

# Vistas para Requisitos de Accesibilidad
@login_required
def lista_requisitos(request):
    requisitos = RequisitoAccesibilidad.objects.all()
    return render(request, 'accesibilidad/requisito_list.html', {'requisitos': requisitos})

@login_required
def crear_requisito(request):
    if request.method == 'POST':
        form = RequisitoAccesibilidadForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Requisito de accesibilidad creado exitosamente.')
            return redirect('lista_requisitos')
    else:
        form = RequisitoAccesibilidadForm()
    return render(request, 'accesibilidad/requisito_form.html', {'form': form, 'titulo': 'Crear Requisito'})

@login_required
def editar_requisito(request, pk):
    requisito = get_object_or_404(RequisitoAccesibilidad, pk=pk)
    if request.method == 'POST':
        form = RequisitoAccesibilidadForm(request.POST, instance=requisito)
        if form.is_valid():
            form.save()
            messages.success(request, 'Requisito de accesibilidad actualizado exitosamente.')
            return redirect('lista_requisitos')
    else:
        form = RequisitoAccesibilidadForm(instance=requisito)
    return render(request, 'accesibilidad/requisito_form.html', {'form': form, 'titulo': 'Editar Requisito'})

@login_required
def eliminar_requisito(request, pk):
    requisito = get_object_or_404(RequisitoAccesibilidad, pk=pk)
    if request.method == 'POST':
        requisito.delete()
        messages.success(request, 'Requisito de accesibilidad eliminado exitosamente.')
        return redirect('lista_requisitos')
    return render(request, 'accesibilidad/requisito_confirm_delete.html', {'requisito': requisito})

# Vistas para Evaluaciones de Accesibilidad
@login_required
def lista_evaluaciones(request):
    evaluaciones = EvaluacionAccesibilidad.objects.all()
    return render(request, 'accesibilidad/evaluacion_list.html', {'evaluaciones': evaluaciones})

@login_required
def crear_evaluacion(request):
    if request.method == 'POST':
        form = EvaluacionAccesibilidadForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Evaluación de accesibilidad creada exitosamente.')
            return redirect('lista_evaluaciones')
    else:
        form = EvaluacionAccesibilidadForm()
    return render(request, 'accesibilidad/evaluacion_form.html', {'form': form, 'titulo': 'Crear Evaluación'})

@login_required
def editar_evaluacion(request, pk):
    evaluacion = get_object_or_404(EvaluacionAccesibilidad, pk=pk)
    if request.method == 'POST':
        form = EvaluacionAccesibilidadForm(request.POST, instance=evaluacion)
        if form.is_valid():
            form.save()
            messages.success(request, 'Evaluación de accesibilidad actualizada exitosamente.')
            return redirect('lista_evaluaciones')
    else:
        form = EvaluacionAccesibilidadForm(instance=evaluacion)
    return render(request, 'accesibilidad/evaluacion_form.html', {'form': form, 'titulo': 'Editar Evaluación'})

@login_required
def eliminar_evaluacion(request, pk):
    evaluacion = get_object_or_404(EvaluacionAccesibilidad, pk=pk)
    if request.method == 'POST':
        evaluacion.delete()
        messages.success(request, 'Evaluación de accesibilidad eliminada exitosamente.')
        return redirect('lista_evaluaciones')
    return render(request, 'accesibilidad/evaluacion_confirm_delete.html', {'evaluacion': evaluacion})

# Vistas para Evaluación de Requisitos
@login_required
def lista_evaluaciones_requisitos(request):
    evaluaciones_requisitos = EvaluacionRequisito.objects.all()
    return render(request, 'accesibilidad/evaluacion_requisito_list.html', {'evaluaciones_requisitos': evaluaciones_requisitos})

@login_required
def crear_evaluacion_requisito(request):
    if request.method == 'POST':
        form = EvaluacionRequisitoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Evaluación de requisito creada exitosamente.')
            return redirect('lista_evaluaciones_requisitos')
    else:
        form = EvaluacionRequisitoForm()
    return render(request, 'accesibilidad/evaluacion_requisito_form.html', {'form': form, 'titulo': 'Crear Evaluación de Requisito'})

@login_required
def editar_evaluacion_requisito(request, pk):
    evaluacion_requisito = get_object_or_404(EvaluacionRequisito, pk=pk)
    if request.method == 'POST':
        form = EvaluacionRequisitoForm(request.POST, instance=evaluacion_requisito)
        if form.is_valid():
            form.save()
            messages.success(request, 'Evaluación de requisito actualizada exitosamente.')
            return redirect('lista_evaluaciones_requisitos')
    else:
        form = EvaluacionRequisitoForm(instance=evaluacion_requisito)
    return render(request, 'accesibilidad/evaluacion_requisito_form.html', {'form': form, 'titulo': 'Editar Evaluación de Requisito'})

@login_required
def eliminar_evaluacion_requisito(request, pk):
    evaluacion_requisito = get_object_or_404(EvaluacionRequisito, pk=pk)
    if request.method == 'POST':
        evaluacion_requisito.delete()
        messages.success(request, 'Evaluación de requisito eliminada exitosamente.')
        return redirect('lista_evaluaciones_requisitos')
    return render(request, 'accesibilidad/evaluacion_requisito_confirm_delete.html', {'evaluacion_requisito': evaluacion_requisito})
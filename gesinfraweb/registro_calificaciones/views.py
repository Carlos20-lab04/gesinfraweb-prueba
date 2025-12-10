from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Avg, Count, Sum, F
from django.http import HttpResponse, JsonResponse
from django.template.loader import render_to_string
from django.core.paginator import Paginator
import json
from datetime import datetime

from .models import Estudiante, Profesor, Curso, Calificacion, Matricula, ReporteCalificaciones
from .forms import (
    EstudianteForm, ProfesorForm, CursoForm, CalificacionForm, 
    MatriculaForm, ReporteCalificacionesForm, FiltroCalificacionesForm,
    BusquedaEstudianteForm, RegistroMultipleCalificacionesForm
)

# ============================================
# VISTAS PARA ESTUDIANTES
# ============================================
@login_required
def lista_estudiantes(request):
    form_busqueda = BusquedaEstudianteForm(request.GET or None)
    estudiantes = Estudiante.objects.all().select_related('usuario')

    if form_busqueda.is_valid():
        termino = form_busqueda.cleaned_data.get('termino_busqueda')
        año_lectivo = form_busqueda.cleaned_data.get('año_lectivo')

        if termino:
            estudiantes = estudiantes.filter(
                Q(usuario__first_name__icontains=termino) |
                Q(usuario__last_name__icontains=termino) |
                Q(codigo_estudiante__icontains=termino) |
                Q(cedula__icontains=termino)
            )
        if año_lectivo:
            estudiantes = estudiantes.filter(año_lectivo__icontains=año_lectivo)

    # Paginación
    paginator = Paginator(estudiantes, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'registro_calificaciones/estudiante_list.html', {
        'page_obj': page_obj,
        'form_busqueda': form_busqueda,
        'total_estudiantes': estudiantes.count()
    })

@login_required
def detalle_estudiante(request, pk):
    estudiante = get_object_or_404(Estudiante, pk=pk)
    
    # Obtener matrículas del estudiante
    matriculas = Matricula.objects.filter(estudiante=estudiante).select_related('curso')
    
    # Obtener calificaciones del estudiante
    calificaciones = Calificacion.objects.filter(
        matricula__estudiante=estudiante
    ).select_related('matricula__curso', 'profesor').order_by('-fecha_registro')
    
    # Calcular estadísticas
    if calificaciones.exists():
        estadisticas = calificaciones.aggregate(
            promedio=Avg('nota'),
            total=Count('id'),
            max_nota=Count('nota'),
            min_nota=Count('nota')
        )
        promedio = estadisticas['promedio'] or 0
    else:
        promedio = 0
        estadisticas = {'total': 0}

    return render(request, 'registro_calificaciones/estudiante_detail.html', {
        'estudiante': estudiante,
        'matriculas': matriculas,
        'calificaciones': calificaciones[:10],  # Últimas 10 calificaciones
        'promedio': round(promedio, 2),
        'total_calificaciones': estadisticas['total']
    })

@login_required
def crear_estudiante(request):
    if request.method == 'POST':
        form = EstudianteForm(request.POST)
        if form.is_valid():
            estudiante = form.save()
            messages.success(request, f'Estudiante {estudiante} creado exitosamente.')
            return redirect('lista_estudiantes')
        else:
            messages.error(request, 'Por favor, corrija los errores en el formulario.')
    else:
        form = EstudianteForm()
    
    return render(request, 'registro_calificaciones/estudiante_form.html', {
        'form': form, 
        'titulo': 'Crear Estudiante',
        'accion': 'crear'
    })

@login_required
def editar_estudiante(request, pk):
    estudiante = get_object_or_404(Estudiante, pk=pk)
    
    if request.method == 'POST':
        form = EstudianteForm(request.POST, instance=estudiante)
        if form.is_valid():
            form.save()
            messages.success(request, f'Estudiante {estudiante} actualizado exitosamente.')
            return redirect('detalle_estudiante', pk=estudiante.pk)
        else:
            messages.error(request, 'Por favor, corrija los errores en el formulario.')
    else:
        form = EstudianteForm(instance=estudiante)
    
    return render(request, 'registro_calificaciones/estudiante_form.html', {
        'form': form, 
        'titulo': 'Editar Estudiante',
        'accion': 'editar',
        'estudiante': estudiante
    })

@login_required
def eliminar_estudiante(request, pk):
    estudiante = get_object_or_404(Estudiante, pk=pk)
    
    if request.method == 'POST':
        nombre_completo = f"{estudiante.usuario.first_name} {estudiante.usuario.last_name}"
        estudiante.delete()
        messages.success(request, f'Estudiante {nombre_completo} eliminado exitosamente.')
        return redirect('lista_estudiantes')
    
    return render(request, 'registro_calificaciones/estudiante_confirm_delete.html', {
        'estudiante': estudiante
    })

# ============================================
# VISTAS PARA MATRÍCULAS (NUEVAS)
# ============================================
@login_required
def lista_matriculas(request):
    matriculas = Matricula.objects.all().select_related('estudiante', 'curso')
    
    # Filtros
    estado = request.GET.get('estado')
    curso_id = request.GET.get('curso_id')
    
    if estado:
        matriculas = matriculas.filter(estado=estado)
    if curso_id:
        matriculas = matriculas.filter(curso_id=curso_id)
    
    # Paginación
    paginator = Paginator(matriculas, 15)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    cursos = Curso.objects.all()
    
    return render(request, 'registro_calificaciones/matricula_list.html', {
        'page_obj': page_obj,
        'cursos': cursos,
        'estado_filtro': estado,
        'total_matriculas': matriculas.count()
    })

@login_required
def crear_matricula(request):
    if request.method == 'POST':
        form = MatriculaForm(request.POST)
        if form.is_valid():
            matricula = form.save()
            messages.success(request, f'Matrícula de {matricula.estudiante} en {matricula.curso} creada exitosamente.')
            return redirect('lista_matriculas')
        else:
            messages.error(request, 'Por favor, corrija los errores en el formulario.')
    else:
        form = MatriculaForm()
    
    return render(request, 'registro_calificaciones/matricula_form.html', {
        'form': form, 
        'titulo': 'Crear Matrícula',
        'accion': 'crear'
    })

@login_required
def editar_matricula(request, pk):
    matricula = get_object_or_404(Matricula, pk=pk)
    
    if request.method == 'POST':
        form = MatriculaForm(request.POST, instance=matricula)
        if form.is_valid():
            form.save()
            messages.success(request, 'Matrícula actualizada exitosamente.')
            return redirect('lista_matriculas')
        else:
            messages.error(request, 'Por favor, corrija los errores en el formulario.')
    else:
        form = MatriculaForm(instance=matricula)
    
    return render(request, 'registro_calificaciones/matricula_form.html', {
        'form': form, 
        'titulo': 'Editar Matrícula',
        'accion': 'editar',
        'matricula': matricula
    })

@login_required
def eliminar_matricula(request, pk):
    matricula = get_object_or_404(Matricula, pk=pk)
    
    if request.method == 'POST':
        matricula.delete()
        messages.success(request, 'Matrícula eliminada exitosamente.')
        return redirect('lista_matriculas')
    
    return render(request, 'registro_calificaciones/matricula_confirm_delete.html', {
        'matricula': matricula
    })

@login_required
def matricular_estudiante_curso(request, estudiante_id):
    """Vista específica para matricular un estudiante en un curso"""
    estudiante = get_object_or_404(Estudiante, pk=estudiante_id)
    
    if request.method == 'POST':
        form = MatriculaForm(request.POST)
        if form.is_valid():
            matricula = form.save(commit=False)
            matricula.estudiante = estudiante
            matricula.save()
            
            messages.success(request, f'Estudiante matriculado en {matricula.curso} exitosamente.')
            return redirect('detalle_estudiante', pk=estudiante_id)
        else:
            messages.error(request, 'Por favor, corrija los errores en el formulario.')
    else:
        form = MatriculaForm(initial={'estudiante': estudiante})
    
    # Filtrar cursos del mismo año lectivo del estudiante
    if estudiante.año_lectivo:
        form.fields['curso'].queryset = Curso.objects.filter(año_lectivo=estudiante.año_lectivo)
    
    return render(request, 'registro_calificaciones/matricular_estudiante.html', {
        'form': form,
        'estudiante': estudiante,
        'titulo': f'Matricular a {estudiante}'
    })

# ============================================
# VISTAS PARA CALIFICACIONES (ACTUALIZADAS)
# ============================================
@login_required
def lista_calificaciones(request):
    form_filtro = FiltroCalificacionesForm(request.GET or None)
    calificaciones = Calificacion.objects.all().select_related(
        'matricula__estudiante', 
        'matricula__curso', 
        'profesor'
    ).order_by('-fecha_registro')

    if form_filtro.is_valid():
        # Aplicar filtros
        año_lectivo = form_filtro.cleaned_data.get('año_lectivo')
        periodo_academico = form_filtro.cleaned_data.get('periodo_academico')
        curso = form_filtro.cleaned_data.get('curso')
        estudiante = form_filtro.cleaned_data.get('estudiante')
        estado_matricula = form_filtro.cleaned_data.get('estado_matricula')
        nota_minima = form_filtro.cleaned_data.get('nota_minima')
        nota_maxima = form_filtro.cleaned_data.get('nota_maxima')
        tipo_evaluacion = form_filtro.cleaned_data.get('tipo_evaluacion')

        if año_lectivo:
            calificaciones = calificaciones.filter(
                Q(matricula__curso__año_lectivo__icontains=año_lectivo) |
                Q(matricula__estudiante__año_lectivo__icontains=año_lectivo)
            )
        if periodo_academico:
            calificaciones = calificaciones.filter(periodo_academico__icontains=periodo_academico)
        if curso:
            calificaciones = calificaciones.filter(matricula__curso=curso)
        if estudiante:
            calificaciones = calificaciones.filter(matricula__estudiante=estudiante)
        if estado_matricula:
            calificaciones = calificaciones.filter(matricula__estado=estado_matricula)
        if nota_minima is not None:
            calificaciones = calificaciones.filter(nota__gte=nota_minima)
        if nota_maxima is not None:
            calificaciones = calificaciones.filter(nota__lte=nota_maxima)
        if tipo_evaluacion:
            calificaciones = calificaciones.filter(tipo_evaluacion=tipo_evaluacion)

    # Calcular estadísticas
    estadisticas = calificaciones.aggregate(
        promedio=Avg('nota'),
        total=Count('id'),
        max_nota=Count('nota'),
        min_nota=Count('nota')
    )

    # Paginación
    paginator = Paginator(calificaciones, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'registro_calificaciones/calificacion_list.html', {
        'page_obj': page_obj,
        'form_filtro': form_filtro,
        'estadisticas': estadisticas,
        'total_calificaciones': calificaciones.count()
    })

@login_required
def crear_calificacion(request):
    if request.method == 'POST':
        form = CalificacionForm(request.POST)
        if form.is_valid():
            calificacion = form.save()
            messages.success(request, 'Calificación creada exitosamente.')
            return redirect('lista_calificaciones')
        else:
            messages.error(request, 'Por favor, corrija los errores en el formulario.')
    else:
        form = CalificacionForm()
    
    return render(request, 'registro_calificaciones/calificacion_form.html', {
        'form': form, 
        'titulo': 'Crear Calificación',
        'accion': 'crear'
    })

@login_required
def editar_calificacion(request, pk):
    calificacion = get_object_or_404(Calificacion, pk=pk)
    
    if request.method == 'POST':
        form = CalificacionForm(request.POST, instance=calificacion)
        if form.is_valid():
            form.save()
            messages.success(request, 'Calificación actualizada exitosamente.')
            return redirect('lista_calificaciones')
        else:
            messages.error(request, 'Por favor, corrija los errores en el formulario.')
    else:
        form = CalificacionForm(instance=calificacion)
    
    return render(request, 'registro_calificaciones/calificacion_form.html', {
        'form': form, 
        'titulo': 'Editar Calificación',
        'accion': 'editar',
        'calificacion': calificacion
    })

@login_required
def eliminar_calificacion(request, pk):
    calificacion = get_object_or_404(Calificacion, pk=pk)
    
    if request.method == 'POST':
        calificacion.delete()
        messages.success(request, 'Calificación eliminada exitosamente.')
        return redirect('lista_calificaciones')
    
    return render(request, 'registro_calificaciones/calificacion_confirm_delete.html', {
        'calificacion': calificacion
    })

@login_required
def registrar_calificacion_estudiante(request, estudiante_id):
    """Registrar calificación para un estudiante específico"""
    estudiante = get_object_or_404(Estudiante, pk=estudiante_id)
    
    # Obtener solo matrículas activas del estudiante
    matriculas = Matricula.objects.filter(estudiante=estudiante, estado='activo').select_related('curso')
    
    if request.method == 'POST':
        form = CalificacionForm(request.POST)
        if form.is_valid():
            calificacion = form.save()
            messages.success(request, f'Calificación registrada para {estudiante}.')
            return redirect('detalle_estudiante', pk=estudiante_id)
        else:
            messages.error(request, 'Por favor, corrija los errores en el formulario.')
    else:
        form = CalificacionForm(initial={
            'profesor': Profesor.objects.filter(usuario=request.user).first()
        })
    
    # Limitar las opciones de matrícula a las del estudiante
    form.fields['matricula'].queryset = matriculas
    
    return render(request, 'registro_calificaciones/registrar_calificacion_estudiante.html', {
        'estudiante': estudiante,
        'form': form,
        'matriculas': matriculas,
        'titulo': f'Registrar Calificación para {estudiante}'
    })

@login_required
def historial_calificaciones_estudiante(request, estudiante_id):
    """Ver historial completo de calificaciones de un estudiante"""
    estudiante = get_object_or_404(Estudiante, pk=estudiante_id)
    
    calificaciones = Calificacion.objects.filter(
        matricula__estudiante=estudiante
    ).select_related('matricula__curso', 'profesor').order_by('-fecha_registro')
    
    # Agrupar por curso
    cursos_calificaciones = {}
    for cal in calificaciones:
        curso_nombre = cal.matricula.curso.nombre
        if curso_nombre not in cursos_calificaciones:
            cursos_calificaciones[curso_nombre] = []
        cursos_calificaciones[curso_nombre].append(cal)
    
    # Calcular promedio por curso
    promedios_cursos = {}
    for curso, cals in cursos_calificaciones.items():
        promedio = sum(c.nota for c in cals) / len(cals)
        promedios_cursos[curso] = round(promedio, 2)
    
    # Calcular promedio general
    promedio_general = calificaciones.aggregate(Avg('nota'))['nota__avg'] or 0
    
    return render(request, 'registro_calificaciones/historial_calificaciones.html', {
        'estudiante': estudiante,
        'calificaciones': calificaciones,
        'cursos_calificaciones': cursos_calificaciones,
        'promedios_cursos': promedios_cursos,
        'promedio_general': round(promedio_general, 2),
        'total_calificaciones': calificaciones.count()
    })

# ============================================
# VISTAS PARA REGISTRO MÚLTIPLE DE CALIFICACIONES
# ============================================
@login_required
def registro_multiple_calificaciones(request):
    """Registrar calificaciones para múltiples estudiantes en un curso"""
    if request.method == 'POST':
        form = RegistroMultipleCalificacionesForm(request.POST)
        
        if form.is_valid():
            curso = form.cleaned_data['curso']
            tipo_evaluacion = form.cleaned_data['tipo_evaluacion']
            periodo_academico = form.cleaned_data['periodo_academico']
            
            # Obtener todas las matrículas activas en el curso
            matriculas = Matricula.objects.filter(
                curso=curso, 
                estado='activo'
            ).select_related('estudiante')
            
            # Procesar las calificaciones enviadas
            calificaciones_data = request.POST.get('calificaciones', '{}')
            
            try:
                calificaciones_dict = json.loads(calificaciones_data)
                contador = 0
                
                for matricula in matriculas:
                    estudiante_id = str(matricula.estudiante.id)
                    if estudiante_id in calificaciones_dict:
                        nota = calificaciones_dict[estudiante_id].get('nota')
                        observaciones = calificaciones_dict[estudiante_id].get('observaciones', '')
                        
                        if nota and nota.strip():
                            # Crear o actualizar calificación
                            calificacion, created = Calificacion.objects.update_or_create(
                                matricula=matricula,
                                tipo_evaluacion=tipo_evaluacion,
                                periodo_academico=periodo_academico,
                                defaults={
                                    'nota': float(nota),
                                    'observaciones': observaciones,
                                    'profesor': Profesor.objects.filter(usuario=request.user).first()
                                }
                            )
                            contador += 1
                
                messages.success(request, f'{contador} calificaciones registradas exitosamente.')
                return redirect('lista_calificaciones')
                
            except json.JSONDecodeError:
                messages.error(request, 'Error al procesar los datos de calificaciones.')
    else:
        form = RegistroMultipleCalificacionesForm()
    
    return render(request, 'registro_calificaciones/registro_multiple_form.html', {
        'form': form,
        'titulo': 'Registro Múltiple de Calificaciones'
    })

@login_required
def obtener_estudiantes_curso(request, curso_id):
    """Obtener estudiantes matriculados en un curso para registro múltiple"""
    curso = get_object_or_404(Curso, pk=curso_id)
    matriculas = Matricula.objects.filter(
        curso=curso, 
        estado='activo'
    ).select_related('estudiante', 'estudiante__usuario')
    
    estudiantes_data = []
    for matricula in matriculas:
        estudiantes_data.append({
            'id': matricula.estudiante.id,
            'nombre': f"{matricula.estudiante.usuario.first_name} {matricula.estudiante.usuario.last_name}",
            'codigo': matricula.estudiante.codigo_estudiante,
            'matricula_id': matricula.id
        })
    
    return JsonResponse({'estudiantes': estudiantes_data})

# ============================================
# VISTAS PARA REPORTES
# ============================================
@login_required
def generar_reporte_calificaciones(request):
    """Generar reporte de calificaciones"""
    if request.method == 'POST':
        form = ReporteCalificacionesForm(request.POST)
        if form.is_valid():
            reporte = form.save(commit=False)
            reporte.generado_por = request.user
            reporte.save()
            
            messages.success(request, 'Reporte generado exitosamente.')
            return redirect('lista_reportes_calificaciones')
        else:
            messages.error(request, 'Por favor, corrija los errores en el formulario.')
    else:
        form = ReporteCalificacionesForm()
    
    return render(request, 'registro_calificaciones/generar_reporte.html', {
        'form': form,
        'titulo': 'Generar Reporte de Calificaciones'
    })

@login_required
def lista_reportes_calificaciones(request):
    """Listar reportes generados"""
    reportes = ReporteCalificaciones.objects.all().order_by('-fecha_generacion')
    
    return render(request, 'registro_calificaciones/reporte_list.html', {
        'reportes': reportes,
        'total_reportes': reportes.count()
    })

# ============================================
# VISTAS PARA PROFESORES (MANTENIDAS)
# ============================================
@login_required
def lista_profesores(request):
    profesores = Profesor.objects.all().select_related('usuario')
    return render(request, 'registro_calificaciones/profesor_list.html', {'profesores': profesores})

@login_required
def crear_profesor(request):
    if request.method == 'POST':
        form = ProfesorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profesor creado exitosamente.')
            return redirect('lista_profesores')
    else:
        form = ProfesorForm()
    return render(request, 'registro_calificaciones/profesor_form.html', {'form': form, 'titulo': 'Crear Profesor'})

@login_required
def editar_profesor(request, pk):
    profesor = get_object_or_404(Profesor, pk=pk)
    if request.method == 'POST':
        form = ProfesorForm(request.POST, instance=profesor)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profesor actualizado exitosamente.')
            return redirect('lista_profesores')
    else:
        form = ProfesorForm(instance=profesor)
    return render(request, 'registro_calificaciones/profesor_form.html', {'form': form, 'titulo': 'Editar Profesor'})

@login_required
def eliminar_profesor(request, pk):
    profesor = get_object_or_404(Profesor, pk=pk)
    if request.method == 'POST':
        profesor.delete()
        messages.success(request, 'Profesor eliminado exitosamente.')
        return redirect('lista_profesores')
    return render(request, 'registro_calificaciones/profesor_confirm_delete.html', {'profesor': profesor})

# ============================================
# VISTAS PARA CURSOS (ACTUALIZADAS)
# ============================================
@login_required
def lista_cursos(request):
    cursos = Curso.objects.all().select_related('profesor')
    
    # Filtro por año lectivo
    año_lectivo = request.GET.get('año_lectivo')
    if año_lectivo:
        cursos = cursos.filter(año_lectivo__icontains=año_lectivo)
    
    return render(request, 'registro_calificaciones/curso_list.html', {
        'cursos': cursos,
        'año_lectivo_filtro': año_lectivo
    })

@login_required
def crear_curso(request):
    if request.method == 'POST':
        form = CursoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Curso creado exitosamente.')
            return redirect('lista_cursos')
    else:
        form = CursoForm()
    return render(request, 'registro_calificaciones/curso_form.html', {'form': form, 'titulo': 'Crear Curso'})

@login_required
def editar_curso(request, pk):
    curso = get_object_or_404(Curso, pk=pk)
    if request.method == 'POST':
        form = CursoForm(request.POST, instance=curso)
        if form.is_valid():
            form.save()
            messages.success(request, 'Curso actualizado exitosamente.')
            return redirect('lista_cursos')
    else:
        form = CursoForm(instance=curso)
    return render(request, 'registro_calificaciones/curso_form.html', {'form': form, 'titulo': 'Editar Curso'})

@login_required
def eliminar_curso(request, pk):
    curso = get_object_or_404(Curso, pk=pk)
    if request.method == 'POST':
        curso.delete()
        messages.success(request, 'Curso eliminado exitosamente.')
        return redirect('lista_cursos')
    return render(request, 'registro_calificaciones/curso_confirm_delete.html', {'curso': curso})

# ============================================
# VISTAS DASHBOARD Y ESTADÍSTICAS
# ============================================
@login_required
def dashboard_calificaciones(request):
    """Dashboard con estadísticas de calificaciones"""
    # Estadísticas generales
    total_estudiantes = Estudiante.objects.count()
    total_profesores = Profesor.objects.count()
    total_cursos = Curso.objects.count()
    total_calificaciones = Calificacion.objects.count()
    
    # Promedio general de calificaciones
    promedio_general = Calificacion.objects.aggregate(Avg('nota'))['nota__avg'] or 0
    
    # Estudiantes con mejor promedio (top 5)
    mejores_estudiantes = []
    for estudiante in Estudiante.objects.all()[:5]:
        promedio = Calificacion.objects.filter(
            matricula__estudiante=estudiante
        ).aggregate(Avg('nota'))['nota__avg'] or 0
        if promedio > 0:
            mejores_estudiantes.append({
                'estudiante': estudiante,
                'promedio': round(promedio, 2)
            })
    
    # Ordenar por promedio descendente
    mejores_estudiantes.sort(key=lambda x: x['promedio'], reverse=True)
    
    # Cursos con más estudiantes
    cursos_populares = Curso.objects.annotate(
        num_estudiantes=Count('matricula')
    ).order_by('-num_estudiantes')[:5]
    
    # Distribución de calificaciones
    distribucion = {
        '0-5': Calificacion.objects.filter(nota__gte=0, nota__lt=5).count(),
        '5-7': Calificacion.objects.filter(nota__gte=5, nota__lt=7).count(),
        '7-9': Calificacion.objects.filter(nota__gte=7, nota__lt=9).count(),
        '9-10': Calificacion.objects.filter(nota__gte=9, nota__lte=10).count(),
    }
    
    return render(request, 'registro_calificaciones/dashboard.html', {
        'total_estudiantes': total_estudiantes,
        'total_profesores': total_profesores,
        'total_cursos': total_cursos,
        'total_calificaciones': total_calificaciones,
        'promedio_general': round(promedio_general, 2),
        'mejores_estudiantes': mejores_estudiantes,
        'cursos_populares': cursos_populares,
        'distribucion': distribucion,
        'titulo': 'Dashboard de Calificaciones'
    })

@login_required
def estadisticas_generales(request):
    """Página de estadísticas generales"""
    # Obtener datos para gráficos
    años_lectivos = Estudiante.objects.values_list('año_lectivo', flat=True).distinct()
    
    estadisticas_por_año = []
    for año in años_lectivos:
        if año:
            num_estudiantes = Estudiante.objects.filter(año_lectivo=año).count()
            num_calificaciones = Calificacion.objects.filter(
                matricula__estudiante__año_lectivo=año
            ).count()
            promedio_año = Calificacion.objects.filter(
                matricula__estudiante__año_lectivo=año
            ).aggregate(Avg('nota'))['nota__avg'] or 0
            
            estadisticas_por_año.append({
                'año': año,
                'estudiantes': num_estudiantes,
                'calificaciones': num_calificaciones,
                'promedio': round(promedio_año, 2)
            })
    
    return render(request, 'registro_calificaciones/estadisticas_generales.html', {
        'estadisticas_por_año': estadisticas_por_año,
        'titulo': 'Estadísticas Generales'
    })
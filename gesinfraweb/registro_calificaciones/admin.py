from django.contrib import admin
from .models import Estudiante, Profesor, Curso, Matricula, Calificacion, ReporteCalificaciones

# Registro de modelos en el admin

@admin.register(Estudiante)
class EstudianteAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'codigo_estudiante', 'cedula', 'año_lectivo', 'telefono')
    list_filter = ('año_lectivo',)
    search_fields = ('usuario__first_name', 'usuario__last_name', 'codigo_estudiante', 'cedula')
    ordering = ('usuario__last_name', 'usuario__first_name')

@admin.register(Profesor)
class ProfesorAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'codigo_profesor', 'especialidad', 'telefono')
    search_fields = ('usuario__first_name', 'usuario__last_name', 'codigo_profesor', 'especialidad')
    ordering = ('usuario__last_name', 'usuario__first_name')

@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ('codigo_curso', 'nombre', 'creditos', 'año_lectivo', 'profesor')
    list_filter = ('año_lectivo', 'profesor')  # Cambiado de 'semestre' a 'año_lectivo'
    search_fields = ('codigo_curso', 'nombre', 'año_lectivo')
    ordering = ('año_lectivo', 'nombre')

@admin.register(Matricula)
class MatriculaAdmin(admin.ModelAdmin):
    list_display = ('estudiante', 'curso', 'fecha_matricula', 'estado')
    list_filter = ('estado', 'curso', 'fecha_matricula')
    search_fields = ('estudiante__usuario__first_name', 'estudiante__usuario__last_name', 'curso__nombre')
    ordering = ('-fecha_matricula',)

@admin.register(Calificacion)
class CalificacionAdmin(admin.ModelAdmin):
    list_display = ('matricula', 'profesor', 'tipo_evaluacion', 'nota', 'periodo_academico', 'fecha_registro')
    list_filter = ('tipo_evaluacion', 'periodo_academico', 'profesor')  # Eliminado 'curso' porque ahora está en matricula
    search_fields = ('matricula__estudiante__usuario__first_name', 
                     'matricula__estudiante__usuario__last_name',
                     'matricula__curso__nombre',
                     'profesor__usuario__first_name',
                     'profesor__usuario__last_name')
    ordering = ('-fecha_registro',)
    
    # Métodos para mostrar estudiante y curso indirectamente
    def estudiante_display(self, obj):
        return obj.matricula.estudiante
    estudiante_display.short_description = 'Estudiante'
    
    def curso_display(self, obj):
        return obj.matricula.curso
    curso_display.short_description = 'Curso'

@admin.register(ReporteCalificaciones)
class ReporteCalificacionesAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'tipo_reporte', 'fecha_generacion', 'generado_por')
    list_filter = ('tipo_reporte', 'fecha_generacion')
    search_fields = ('titulo', 'generado_por__username')
    ordering = ('-fecha_generacion',)
from django.contrib import admin
from .models import RequisitoAccesibilidad, EvaluacionAccesibilidad, EvaluacionRequisito

@admin.register(RequisitoAccesibilidad)
class RequisitoAccesibilidadAdmin(admin.ModelAdmin):
    list_display = ['codigo_requisito', 'nombre', 'categoria', 'nivel_prioridad']
    list_filter = ['categoria', 'nivel_prioridad']
    search_fields = ['codigo_requisito', 'nombre']

@admin.register(EvaluacionAccesibilidad)
class EvaluacionAccesibilidadAdmin(admin.ModelAdmin):
    list_display = ['estudiante', 'fecha_evaluacion', 'tecnologias_asistencia']
    list_filter = ['fecha_evaluacion']
    search_fields = ['estudiante__usuario__first_name', 'estudiante__usuario__last_name']

@admin.register(EvaluacionRequisito)
class EvaluacionRequisitoAdmin(admin.ModelAdmin):
    list_display = ['evaluacion', 'requisito', 'cumple']
    list_filter = ['cumple', 'requisito__categoria']
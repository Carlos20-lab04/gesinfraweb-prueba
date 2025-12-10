from django.urls import path
from . import views

app_name = 'registro_calificaciones'

urlpatterns = [
    # Estudiantes
    path('estudiantes/', views.lista_estudiantes, name='lista_estudiantes'),
    path('estudiantes/crear/', views.crear_estudiante, name='crear_estudiante'),
    path('estudiantes/<int:pk>/editar/', views.editar_estudiante, name='editar_estudiante'),
    path('estudiantes/<int:pk>/eliminar/', views.eliminar_estudiante, name='eliminar_estudiante'),
    path('estudiantes/<int:pk>/', views.detalle_estudiante, name='detalle_estudiante'),
    path('estudiantes/<int:estudiante_id>/matricular/', views.matricular_estudiante_curso, name='matricular_estudiante_curso'),
    path('estudiantes/<int:estudiante_id>/calificar/', views.registrar_calificacion_estudiante, name='registrar_calificacion_estudiante'),
    path('estudiantes/<int:estudiante_id>/historial/', views.historial_calificaciones_estudiante, name='historial_calificaciones_estudiante'),
    
    # Matrículas
    path('matriculas/', views.lista_matriculas, name='lista_matriculas'),
    path('matriculas/crear/', views.crear_matricula, name='crear_matricula'),
    path('matriculas/<int:pk>/editar/', views.editar_matricula, name='editar_matricula'),
    path('matriculas/<int:pk>/eliminar/', views.eliminar_matricula, name='eliminar_matricula'),
    
    # Profesores
    path('profesores/', views.lista_profesores, name='lista_profesores'),
    path('profesores/crear/', views.crear_profesor, name='crear_profesor'),
    path('profesores/<int:pk>/editar/', views.editar_profesor, name='editar_profesor'),
    path('profesores/<int:pk>/eliminar/', views.eliminar_profesor, name='eliminar_profesor'),
    
    # Cursos
    path('cursos/', views.lista_cursos, name='lista_cursos'),
    path('cursos/crear/', views.crear_curso, name='crear_curso'),
    path('cursos/<int:pk>/editar/', views.editar_curso, name='editar_curso'),
    path('cursos/<int:pk>/eliminar/', views.eliminar_curso, name='eliminar_curso'),
    
    # Calificaciones
    path('calificaciones/', views.lista_calificaciones, name='lista_calificaciones'),
    path('calificaciones/crear/', views.crear_calificacion, name='crear_calificacion'),
    path('calificaciones/<int:pk>/editar/', views.editar_calificacion, name='editar_calificacion'),
    path('calificaciones/<int:pk>/eliminar/', views.eliminar_calificacion, name='eliminar_calificacion'),
    path('calificaciones/registro-multiple/', views.registro_multiple_calificaciones, name='registro_multiple_calificaciones'),
    
    # API
    path('api/estudiantes-curso/<int:curso_id>/', views.obtener_estudiantes_curso, name='obtener_estudiantes_curso'),
    
    # Reportes
    path('reportes/generar/', views.generar_reporte_calificaciones, name='generar_reporte_calificaciones'),
    path('reportes/', views.lista_reportes_calificaciones, name='lista_reportes_calificaciones'),
    
    # Dashboard y estadísticas
    path('dashboard/', views.dashboard_calificaciones, name='dashboard_calificaciones'),
    path('estadisticas/', views.estadisticas_generales, name='estadisticas_generales'),
    
    # Inicio
    path('', views.dashboard_calificaciones, name='inicio'),
]
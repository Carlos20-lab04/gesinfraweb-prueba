from django.urls import path
from . import views

app_name = 'accesibilidad'

urlpatterns = [
    # Requisitos
    path('requisitos/', views.lista_requisitos, name='lista_requisitos'),
    path('requisitos/crear/', views.crear_requisito, name='crear_requisito'),
    path('requisitos/<int:pk>/editar/', views.editar_requisito, name='editar_requisito'),
    path('requisitos/<int:pk>/eliminar/', views.eliminar_requisito, name='eliminar_requisito'),
    
    # Evaluaciones
    path('evaluaciones/', views.lista_evaluaciones, name='lista_evaluaciones'),
    path('evaluaciones/crear/', views.crear_evaluacion, name='crear_evaluacion'),
    path('evaluaciones/<int:pk>/editar/', views.editar_evaluacion, name='editar_evaluacion'),
    path('evaluaciones/<int:pk>/eliminar/', views.eliminar_evaluacion, name='eliminar_evaluacion'),
    
    # Evaluaciones de Requisitos
    path('evaluaciones-requisitos/', views.lista_evaluaciones_requisitos, name='lista_evaluaciones_requisitos'),
    path('evaluaciones-requisitos/crear/', views.crear_evaluacion_requisito, name='crear_evaluacion_requisito'),
    path('evaluaciones-requisitos/<int:pk>/editar/', views.editar_evaluacion_requisito, name='editar_evaluacion_requisito'),
    path('evaluaciones-requisitos/<int:pk>/eliminar/', views.eliminar_evaluacion_requisito, name='eliminar_evaluacion_requisito'),
]
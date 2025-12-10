"""
URL configuration for gesinfraweb project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
"""
URL configuration for gesinfraweb project.
"""

from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # ✅ CORREGIDO: Solo UNA ruta para registro_calificaciones
    # Elige una de estas dos, pero NO AMBAS:
    
    # Opción 1: Usar 'registro/' (recomendado por consistencia con el nombre de la app)
    path('registro/', include('registro_calificaciones.urls')),
    
    # O Opción 2: Usar 'calificaciones/' (si prefieres ese nombre)
    # path('calificaciones/', include('registro_calificaciones.urls')),
    # PERO NO LAS DOS A LA VEZ
    
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
    
    # Otras apps (sin duplicados)
    path('inventario/', include('inventario_equipos.urls')),
    path('accesibilidad/', include('accesibilidad.urls')),
    
    # Autenticación
    path('accounts/', include('django.contrib.auth.urls')),
]

# Servir archivos media en desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Personalizar admin
admin.site.site_header = "GESINFRA-WEB - Administración"
admin.site.site_title = "Sistema GESINFRA-WEB"
admin.site.index_title = "Panel de Administración"
from django import forms
from .models import Equipo, Mantenimiento, Red

class EquipoForm(forms.ModelForm):
    class Meta:
        model = Equipo
        fields = '__all__'
        widgets = {
            'fecha_adquisicion': forms.DateInput(attrs={'type': 'date'}),
            'especificaciones': forms.Textarea(attrs={'rows': 4}),
        }

class MantenimientoForm(forms.ModelForm):
    class Meta:
        model = Mantenimiento
        fields = '__all__'
        widgets = {
            'fecha_mantenimiento': forms.DateInput(attrs={'type': 'date'}),
            'fecha_proximo_mantenimiento': forms.DateInput(attrs={'type': 'date'}),
            'descripcion': forms.Textarea(attrs={'rows': 4}),
            'observaciones': forms.Textarea(attrs={'rows': 3}),
        }

class RedForm(forms.ModelForm):
    class Meta:
        model = Red
        fields = '__all__'
        widgets = {
            'equipos_conectados': forms.SelectMultiple(attrs={'class': 'form-select'}),
        }
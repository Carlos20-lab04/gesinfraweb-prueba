from django import forms
from .models import RequisitoAccesibilidad, EvaluacionAccesibilidad, EvaluacionRequisito

class RequisitoAccesibilidadForm(forms.ModelForm):
    class Meta:
        model = RequisitoAccesibilidad
        fields = '__all__'
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 4}),
        }

class EvaluacionAccesibilidadForm(forms.ModelForm):
    class Meta:
        model = EvaluacionAccesibilidad
        fields = '__all__'
        widgets = {
            'fecha_evaluacion': forms.DateInput(attrs={'type': 'date'}),
            'resultado': forms.Textarea(attrs={'rows': 4}),
            'recomendaciones': forms.Textarea(attrs={'rows': 4}),
            'tecnologias_asistencia': forms.Textarea(attrs={'rows': 3}),
        }

class EvaluacionRequisitoForm(forms.ModelForm):
    class Meta:
        model = EvaluacionRequisito
        fields = '__all__'
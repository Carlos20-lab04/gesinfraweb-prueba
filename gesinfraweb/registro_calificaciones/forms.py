from django import forms
from .models import Estudiante, Profesor, Curso, Calificacion, Matricula, ReporteCalificaciones
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

class UserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(), required=False, label="Contraseña")
    
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password']
    
    def save(self, commit=True):
        user = super().save(commit=False)
        if self.cleaned_data['password']:
            user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user

class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = ['codigo_estudiante', 'cedula', 'telefono', 'direccion', 'año_lectivo']
        widgets = {
            'direccion': forms.Textarea(attrs={'rows': 3}),
            'año_lectivo': forms.TextInput(attrs={'placeholder': '2025-2026'}),
        }
        labels = {
            'año_lectivo': 'Año Lectivo',
        }
    
    def clean_año_lectivo(self):
        año_lectivo = self.cleaned_data.get('año_lectivo')
        if año_lectivo and not any(c.isdigit() for c in año_lectivo):
            raise ValidationError("El año lectivo debe contener al menos un número (ej: 2025-2026)")
        return año_lectivo

class ProfesorForm(forms.ModelForm):
    class Meta:
        model = Profesor
        fields = ['codigo_profesor', 'especialidad', 'telefono']
        labels = {
            'codigo_profesor': 'Código del Profesor',
            'especialidad': 'Especialidad',
        }

class CursoForm(forms.ModelForm):
    class Meta:
        model = Curso
        fields = ['codigo_curso', 'nombre', 'creditos', 'año_lectivo', 'descripcion', 'profesor']
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 3}),
            'año_lectivo': forms.TextInput(attrs={'placeholder': '2025-2026'}),
        }
        labels = {
            'año_lectivo': 'Año Lectivo',
            'codigo_curso': 'Código del Curso',
        }
    
    def clean_año_lectivo(self):
        año_lectivo = self.cleaned_data.get('año_lectivo')
        if año_lectivo and not any(c.isdigit() for c in año_lectivo):
            raise ValidationError("El año lectivo debe contener al menos un número (ej: 2025-2026)")
        return año_lectivo

class MatriculaForm(forms.ModelForm):
    class Meta:
        model = Matricula
        fields = ['estudiante', 'curso', 'estado']
        widgets = {
            'estado': forms.Select(attrs={'class': 'form-control'}),
        }
        labels = {
            'estudiante': 'Estudiante',
            'curso': 'Curso',
            'estado': 'Estado de Matrícula',
        }
    
    def clean(self):
        cleaned_data = super().clean()
        estudiante = cleaned_data.get('estudiante')
        curso = cleaned_data.get('curso')
        
        if estudiante and curso:
            matricula_existente = Matricula.objects.filter(
                estudiante=estudiante, 
                curso=curso
            ).exclude(pk=self.instance.pk if self.instance else None)
            
            if matricula_existente.exists():
                raise ValidationError(
                    f"El estudiante {estudiante} ya está matriculado en el curso {curso}."
                )
        
        return cleaned_data

class CalificacionForm(forms.ModelForm):
    class Meta:
        model = Calificacion
        fields = ['matricula', 'profesor', 'tipo_evaluacion', 'nota', 'periodo_academico', 'observaciones']
        widgets = {
            'observaciones': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Observaciones adicionales...'}),
            'nota': forms.NumberInput(attrs={'step': '0.01', 'min': '0', 'max': '10', 'class': 'form-control'}),
            'periodo_academico': forms.TextInput(attrs={'placeholder': 'Ej: 2025-I, 2025-II'}),
            'tipo_evaluacion': forms.Select(attrs={'class': 'form-control'}),
        }
        labels = {
            'matricula': 'Matrícula (Estudiante en Curso)',
            'periodo_academico': 'Período Académico',
            'tipo_evaluacion': 'Tipo de Evaluación',
        }
    
    def clean_nota(self):
        nota = self.cleaned_data.get('nota')
        if nota is not None:
            if nota < 0 or nota > 10:
                raise ValidationError("La nota debe estar entre 0 y 10")
            if nota < 7:
                self.cleaned_data.setdefault('observaciones', '')
                if not self.cleaned_data['observaciones']:
                    self.cleaned_data['observaciones'] = 'Nota inferior al aprobatorio.'
        return nota
    
    def clean_periodo_academico(self):
        periodo = self.cleaned_data.get('periodo_academico')
        if periodo:
            if not any(c.isdigit() for c in periodo):
                raise ValidationError("El período académico debe contener al menos un número (ej: 2025-I)")
        return periodo

class ReporteCalificacionesForm(forms.ModelForm):
    class Meta:
        model = ReporteCalificaciones
        fields = ['titulo', 'tipo_reporte', 'parametros']
        widgets = {
            'titulo': forms.TextInput(attrs={'placeholder': 'Ej: Reporte de Calificaciones 2025-I'}),
            'tipo_reporte': forms.Select(attrs={'class': 'form-control'}),
            'parametros': forms.HiddenInput(),
        }
        labels = {
            'titulo': 'Título del Reporte',
            'tipo_reporte': 'Tipo de Reporte',
        }

class FiltroCalificacionesForm(forms.Form):
    ESTADO_CHOICES = [
        ('', 'Todos'),
        ('activo', 'Activo'),
        ('inactivo', 'Inactivo'),
        ('graduado', 'Graduado'),
    ]
    
    año_lectivo = forms.CharField(
        required=False, 
        max_length=20,
        widget=forms.TextInput(attrs={'placeholder': '2025-2026'})
    )
    
    periodo_academico = forms.CharField(
        required=False, 
        max_length=20,
        widget=forms.TextInput(attrs={'placeholder': '2025-I'})
    )
    
    curso = forms.ModelChoiceField(
        queryset=Curso.objects.all(), 
        required=False,
        empty_label="Todos los cursos"
    )
    
    estudiante = forms.ModelChoiceField(
        queryset=Estudiante.objects.all(), 
        required=False,
        empty_label="Todos los estudiantes"
    )
    
    estado_matricula = forms.ChoiceField(
        choices=ESTADO_CHOICES,
        required=False,
        initial='activo'
    )
    
    nota_minima = forms.DecimalField(
        required=False,
        min_value=0,
        max_value=10,
        decimal_places=2,
        widget=forms.NumberInput(attrs={'step': '0.01', 'placeholder': '0.00'})
    )
    
    nota_maxima = forms.DecimalField(
        required=False,
        min_value=0,
        max_value=10,
        decimal_places=2,
        widget=forms.NumberInput(attrs={'step': '0.01', 'placeholder': '10.00'})
    )
    
    tipo_evaluacion = forms.ChoiceField(
        choices=[('', 'Todos')] + Calificacion._meta.get_field('tipo_evaluacion').choices,
        required=False
    )

class BusquedaEstudianteForm(forms.Form):
    termino_busqueda = forms.CharField(
        required=False,
        max_length=100,
        widget=forms.TextInput(attrs={
            'placeholder': 'Buscar por nombre, cédula o código...',
            'class': 'form-control'
        })
    )
    
    año_lectivo = forms.CharField(
        required=False,
        max_length=20,
        widget=forms.TextInput(attrs={'placeholder': 'Filtrar por año lectivo...'})
    )

class RegistroMultipleCalificacionesForm(forms.Form):
    curso = forms.ModelChoiceField(
        queryset=Curso.objects.all(),
        required=True,
        label="Curso"
    )
    
    tipo_evaluacion = forms.ChoiceField(
        choices=Calificacion._meta.get_field('tipo_evaluacion').choices,
        required=True,
        label="Tipo de Evaluación"
    )
    
    periodo_academico = forms.CharField(
        max_length=20,
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'Ej: 2025-I'}),
        label="Período Académico"
    )
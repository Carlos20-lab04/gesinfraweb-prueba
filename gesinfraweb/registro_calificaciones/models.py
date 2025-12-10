from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MaxValueValidator, MinValueValidator  # ✅ Importación correcta

class Estudiante(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    codigo_estudiante = models.CharField(max_length=20, unique=True)
    cedula = models.CharField(max_length=15, unique=True)
    telefono = models.CharField(max_length=15)
    direccion = models.TextField()
    año_lectivo = models.CharField(max_length=20, help_text="Ej: 2025-2026")
    
    def __str__(self):
        return f"{self.usuario.first_name} {self.usuario.last_name} ({self.codigo_estudiante})"

class Profesor(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    codigo_profesor = models.CharField(max_length=20, unique=True)
    especialidad = models.CharField(max_length=100)
    telefono = models.CharField(max_length=15)
    
    def __str__(self):
        return f"Prof. {self.usuario.first_name} {self.usuario.last_name}"

class Curso(models.Model):
    codigo_curso = models.CharField(max_length=20, unique=True)
    nombre = models.CharField(max_length=200)
    creditos = models.IntegerField()
    año_lectivo = models.CharField(max_length=20, help_text="Ej: 2025-2026")
    descripcion = models.TextField(blank=True)
    profesor = models.ForeignKey(Profesor, on_delete=models.SET_NULL, null=True)
    
    def __str__(self):
        return f"{self.nombre} ({self.codigo_curso}) - {self.año_lectivo}"

class Matricula(models.Model):
    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE)
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    fecha_matricula = models.DateField(auto_now_add=True)
    estado = models.CharField(max_length=20, choices=[
        ('activo', 'Activo'),
        ('inactivo', 'Inactivo'),
        ('graduado', 'Graduado'),
        ('retirado', 'Retirado')
    ], default='activo')
    
    class Meta:
        unique_together = ['estudiante', 'curso']
        verbose_name = 'Matrícula'
        verbose_name_plural = 'Matrículas'
    
    def __str__(self):
        return f"{self.estudiante} en {self.curso}"

class Calificacion(models.Model):
    matricula = models.ForeignKey(Matricula, on_delete=models.CASCADE)
    profesor = models.ForeignKey(Profesor, on_delete=models.CASCADE)
    tipo_evaluacion = models.CharField(max_length=50, choices=[
        ('parcial', 'Parcial'),
        ('final', 'Final'),
        ('proyecto', 'Proyecto'),
        ('tarea', 'Tarea'),
        ('quiz', 'Quiz'),
        ('laboratorio', 'Laboratorio')
    ])
    nota = models.DecimalField(
        max_digits=5, 
        decimal_places=2, 
        validators=[
            MinValueValidator(0.0),  # ✅ Corregido: usando MinValueValidator
            MaxValueValidator(10.0)   # ✅ Corregido: usando MaxValueValidator
        ]
    )
    periodo_academico = models.CharField(max_length=20, help_text="Ej: 2025-I, 2025-II")
    fecha_registro = models.DateField(auto_now_add=True)
    observaciones = models.TextField(blank=True)
    
    class Meta:
        unique_together = ['matricula', 'tipo_evaluacion', 'periodo_academico']
        verbose_name_plural = 'Calificaciones'
    
    def __str__(self):
        return f"{self.matricula} - {self.tipo_evaluacion}: {self.nota}"
    
    def obtener_estudiante(self):
        return self.matricula.estudiante
    
    def obtener_curso(self):
        return self.matricula.curso

class ReporteCalificaciones(models.Model):
    titulo = models.CharField(max_length=200)
    tipo_reporte = models.CharField(max_length=50, choices=[
        ('curso', 'Por Curso'),
        ('estudiante', 'Por Estudiante'),
        ('periodo', 'Por Período Académico'),
        ('general', 'General')
    ])
    fecha_generacion = models.DateTimeField(auto_now_add=True)
    archivo = models.FileField(upload_to='reportes_calificaciones/', blank=True, null=True)
    parametros = models.JSONField(default=dict)
    generado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    
    def __str__(self):
        return f"{self.titulo} - {self.fecha_generacion.strftime('%Y-%m-%d')}"
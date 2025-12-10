from django.db import models

class RequisitoAccesibilidad(models.Model):
    CATEGORIA_CHOICES = [
        ('fisica', 'Accesibilidad Física'),
        ('sensorial', 'Accesibilidad Sensorial'),
        ('cognitiva', 'Accesibilidad Cognitiva'),
        ('tecnologica', 'Accesibilidad Tecnológica'),
    ]

    PRIORIDAD_CHOICES = [
        ('alta', 'Alta'),
        ('media', 'Media'),
        ('baja', 'Baja'),
    ]

    codigo_requisito = models.CharField(max_length=20, unique=True)
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    categoria = models.CharField(max_length=20, choices=CATEGORIA_CHOICES)
    nivel_prioridad = models.CharField(max_length=10, choices=PRIORIDAD_CHOICES)

    def __str__(self):
        return self.nombre

class EvaluacionAccesibilidad(models.Model):
    estudiante = models.ForeignKey('registro_calificaciones.Estudiante', on_delete=models.CASCADE)
    fecha_evaluacion = models.DateField()
    resultado = models.TextField()
    recomendaciones = models.TextField()
    tecnologias_asistencia = models.TextField(blank=True)

    def __str__(self):
        return f"Evaluación {self.estudiante} - {self.fecha_evaluacion}"

class EvaluacionRequisito(models.Model):
    evaluacion = models.ForeignKey(EvaluacionAccesibilidad, on_delete=models.CASCADE)
    requisito = models.ForeignKey(RequisitoAccesibilidad, on_delete=models.CASCADE)
    cumple = models.BooleanField()
    observaciones = models.TextField(blank=True)

    class Meta:
        unique_together = ['evaluacion', 'requisito']

    def __str__(self):
        estado = "Cumple" if self.cumple else "No Cumple"
        return f"{self.evaluacion} - {self.requisito}: {estado}"

class TecnologiaAsistencia(models.Model):
    TIPO_TECNOLOGIA_CHOICES = [
        ('software', 'Software'),
        ('hardware', 'Hardware'),
        ('dispositivo', 'Dispositivo Especializado'),
        ('movilidad', 'Ayuda para Movilidad'),
        ('comunicacion', 'Comunicación Aumentativa'),
    ]

    nombre = models.CharField(max_length=200)
    tipo = models.CharField(max_length=20, choices=TIPO_TECNOLOGIA_CHOICES)
    descripcion = models.TextField()
    proveedor = models.CharField(max_length=100, blank=True)
    costo_aproximado = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    disponible = models.BooleanField(default=True)
    requisitos_compatibilidad = models.ManyToManyField(RequisitoAccesibilidad, blank=True)

    def __str__(self):
        return f"{self.nombre} ({self.get_tipo_display()})"
from django.db import models

class Equipo(models.Model):
    TIPO_EQUIPO_CHOICES = [
        ('computadora', 'Computadora'),
        ('laptop', 'Laptop'),
        ('servidor', 'Servidor'),
        ('router', 'Router'),
        ('switch', 'Switch'),
        ('impresora', 'Impresora'),
        ('proyector', 'Proyector'),
        ('tablet', 'Tablet'),
        ('otros', 'Otros'),
    ]
    
    ESTADO_CHOICES = [
        ('activo', 'Activo'),
        ('inactivo', 'Inactivo'),
        ('mantenimiento', 'En Mantenimiento'),
        ('baja', 'Dado de Baja'),
    ]
    
    codigo_inventario = models.CharField(max_length=50, unique=True)
    tipo_equipo = models.CharField(max_length=20, choices=TIPO_EQUIPO_CHOICES)
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    numero_serie = models.CharField(max_length=100, unique=True)
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='activo')
    ubicacion = models.CharField(max_length=100)
    fecha_adquisicion = models.DateField()
    costo = models.DecimalField(max_digits=10, decimal_places=2)
    especificaciones = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.tipo_equipo} {self.marca} {self.modelo}"

class Mantenimiento(models.Model):
    TIPO_MANTENIMIENTO_CHOICES = [
        ('preventivo', 'Preventivo'),
        ('correctivo', 'Correctivo'),
        ('diagnostico', 'Diagnóstico'),
    ]
    
    ESTADO_MANTENIMIENTO_CHOICES = [
        ('programado', 'Programado'),
        ('en_proceso', 'En Proceso'),
        ('completado', 'Completado'),
        ('cancelado', 'Cancelado'),
    ]
    
    equipo = models.ForeignKey(Equipo, on_delete=models.CASCADE)
    fecha_mantenimiento = models.DateField()
    tipo_mantenimiento = models.CharField(max_length=20, choices=TIPO_MANTENIMIENTO_CHOICES)
    descripcion = models.TextField()
    tecnico = models.CharField(max_length=100)
    estado = models.CharField(max_length=20, choices=ESTADO_MANTENIMIENTO_CHOICES)
    fecha_proximo_mantenimiento = models.DateField(null=True, blank=True)
    costo = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    def __str__(self):
        return f"Mantenimiento {self.tipo_mantenimiento} - {self.equipo}"

class Red(models.Model):
    TIPO_RED_CHOICES = [
        ('lan', 'LAN'),
        ('wlan', 'WLAN'),
        ('wan', 'WAN'),
    ]
    
    ESTADO_RED_CHOICES = [
        ('activa', 'Activa'),
        ('inactiva', 'Inactiva'),
        ('mantenimiento', 'En Mantenimiento'),
    ]
    
    nombre_red = models.CharField(max_length=100)
    tipo_red = models.CharField(max_length=10, choices=TIPO_RED_CHOICES)
    direccion_ip = models.GenericIPAddressField()
    mascara_subred = models.GenericIPAddressField()
    gateway = models.GenericIPAddressField()
    dns = models.GenericIPAddressField()
    estado = models.CharField(max_length=20, choices=ESTADO_RED_CHOICES, default='activa')
    ubicacion = models.CharField(max_length=100)
    equipos_conectados = models.ManyToManyField(Equipo, blank=True)
    
    def __str__(self):
        return self.nombre_red
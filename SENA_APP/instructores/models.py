from django.db import models

DOC_CHOICES = [
    ('C.C', 'Cédula de Ciudadanía'),
    ('T.I', 'Tarjeta de Identidad'),
    ('C.E', 'Cédula de Extranjería'),
    ('P.A', 'Pasaporte'),
]

NIVEL_CHOICES = [
    ('TEC', 'Técnico'),
    ('TGL', 'Tecnólogo'),
    ('PRE', 'Pregrado'),
    ('ESP', 'Especialización'),
    ('MAE', 'Maestría'),
    ('DOC', 'Doctorado'),
    ('N.A', 'No Aplica'),
]

class Instructor(models.Model):
    tipo_doc = models.CharField(max_length=3, choices=DOC_CHOICES, default='C.C', verbose_name="Tipo de Documento")
    nombre = models.CharField(max_length=100, verbose_name="Nombre Completo")
    especialidad = models.CharField(max_length=100, verbose_name="Especialidad o Área")
    documento = models.CharField(max_length=20, unique=True, verbose_name="Número de Documento")
    
    fecha_nacimiento = models.DateField(verbose_name="Fecha de Nacimiento")
    ciudad = models.CharField(max_length=100, verbose_name="Ciudad de Residencia")
    nivel_formacion = models.CharField(max_length=3, choices=NIVEL_CHOICES, default='N.A', verbose_name="Nivel de Formación")
    experiencia = models.PositiveIntegerField(default=0, verbose_name="Años de Experiencia")
    activo = models.BooleanField(default=True, verbose_name="Instructor Activo")
    fecha_vinculacion = models.DateField(verbose_name="Fecha de Vinculación")
    
    fecha_registro = models.DateTimeField(auto_now_add=True)
    
    telefono = models.CharField(max_length=20, blank=True, null=True, verbose_name="Teléfono")
    correo = models.EmailField(unique=True, blank=True, null=True, verbose_name="Correo Electrónico")
    programa = models.CharField(max_length=100, blank=True, null=True, verbose_name="Programa Asignado")

    class Meta:
        verbose_name = "Instructor"
        verbose_name_plural = "Instructores"

    def __str__(self):
        return f"{self.nombre} ({self.especialidad})"
    
    def nombre_completo(self):
        return f"{self.nombre}"
from django.db import models

# 1. Modelo Profesor (Uno a Muchos con Curso)
class Profesor(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.nombre

# 2. Modelo Estudiante (Muchos a Muchos con Curso, Uno a Uno con Perfil)
class Estudiante(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.nombre

# 3. Modelo Curso
class Curso(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    # Relación Muchos a Uno: Si se borra el profe, se borran sus cursos (CASCADE)
    profesor = models.ForeignKey(Profesor, on_delete=models.CASCADE, related_name='cursos')
    
    # Relación Muchos a Muchos usando una tabla intermedia ('through')
    estudiantes = models.ManyToManyField(Estudiante, through='Inscripcion', related_name='cursos')

    def __str__(self):
        return self.nombre

# 4. Modelo Intermedio Inscripcion (Tabla con datos extra)
class Inscripcion(models.Model):
    ESTADOS = [
        ('ACTIVO', 'Activo'),
        ('FINALIZADO', 'Finalizado'),
        ('RETIRADO', 'Retirado'),
    ]

    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE)
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    fecha_inscripcion = models.DateField(auto_now_add=True)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='ACTIVO')
    nota_final = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return f"{self.estudiante} en {self.curso}"

# 5. Modelo Perfil (Uno a Uno con Estudiante)
class Perfil(models.Model):
    # OneToOneField asegura que un estudiante tenga solo un perfil y viceversa
    estudiante = models.OneToOneField(Estudiante, on_delete=models.CASCADE, related_name='perfil')
    biografia = models.TextField(blank=True)
    # Nota: ImageField requiere instalar Pillow. Si da problemas, cámbialo a CharField (URL)
    foto = models.ImageField(upload_to='perfiles/', blank=True, null=True) 
    redes_sociales = models.CharField(max_length=200, blank=True, help_text="Link a LinkedIn o GitHub")

    def __str__(self):
        return f"Perfil de {self.estudiante}"
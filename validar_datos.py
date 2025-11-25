# Instrucciones para ejecutar esto:
# 1. Abrir la shell: python manage.py shell
# 2. Copiar y pegar el contenido de abajo (o importar)

from academico.models import Profesor, Curso, Estudiante, Inscripcion, Perfil

print("--- 1. CREANDO DATOS INICIALES ---")

# A. Crear Profesores
prof1 = Profesor.objects.create(nombre="Profesor X", email="x@mutantes.com")
prof2 = Profesor.objects.create(nombre="Severus Snape", email="snape@hogwarts.edu")
print(f"Profesores creados: {Profesor.objects.count()}")

# B. Crear Cursos (Relación Muchos a Uno)
# Snape tiene 2 cursos, Profesor X tiene 1
curso1 = Curso.objects.create(nombre="Defensa Artes Oscuras", descripcion="Defensa", profesor=prof2)
curso2 = Curso.objects.create(nombre="Pociones", descripcion="Química", profesor=prof2)
curso3 = Curso.objects.create(nombre="Control de Poderes", descripcion="Mental", profesor=prof1)
print(f"Cursos creados: {Curso.objects.count()}")

# C. Crear Estudiantes
est1 = Estudiante.objects.create(nombre="Harry Potter", email="harry@magia.com")
est2 = Estudiante.objects.create(nombre="Jean Grey", email="jean@xmen.com")
print(f"Estudiantes creados: {Estudiante.objects.count()}")

# D. Inscripciones (Muchos a Muchos con datos extra)
Inscripcion.objects.create(estudiante=est1, curso=curso1, estado='ACTIVO')
Inscripcion.objects.create(estudiante=est2, curso=curso3, estado='ACTIVO')
# Inscripción con nota para modificar después
ins_harry = Inscripcion.objects.create(estudiante=est1, curso=curso2, estado='ACTIVO', nota_final=None)
print(f"Inscripciones creadas: {Inscripcion.objects.count()}")

print("\n--- 2. MODIFICANDO DATOS ---")

# Modificar nota y estado
ins_harry.nota_final = 7.0
ins_harry.estado = 'FINALIZADO'
ins_harry.save()
print(f"Nota actualizada de Harry: {Inscripcion.objects.get(id=ins_harry.id).nota_final}")

# Crear Perfiles (Uno a Uno)
Perfil.objects.create(estudiante=est1, biografia="El elegido", redes_sociales="insta/harry")
Perfil.objects.create(estudiante=est2, biografia="Mutante nivel 5", redes_sociales="insta/jean")
print(f"Perfil de {est1.nombre}: {est1.perfil.biografia}")

print("\n--- 3. PRUEBA CRÍTICA: BORRADO EN CASCADA ---")

# Contamos cursos ANTES de borrar
total_cursos_antes = Curso.objects.count()
print(f"Total cursos antes de borrar a Snape: {total_cursos_antes}")

# BORRAMOS A SNAPE
print(">>> Ejecutando: prof2.delete() (Adiós Snape)...")
prof2.delete()

# VERIFICACIÓN
# Si Snape tenía 2 cursos, ahora deberían quedar solo 1 (el del Profesor X)
total_cursos_ahora = Curso.objects.count()
print(f"Total cursos que quedan: {total_cursos_ahora}")

if total_cursos_ahora == 1:
    print("✅ ÉXITO: Los cursos de Snape se borraron automáticamente.")
else:
    print("❌ ERROR: Algo falló en el borrado en cascada.")

# Verificar que Harry NO se borró (porque la cascada no debe llegar a él)
existe_harry = Estudiante.objects.filter(nombre="Harry Potter").exists()
if existe_harry:
    print("✅ ÉXITO: El estudiante Harry sigue existiendo.")
else:
    print("❌ ERROR: Se borró al estudiante accidentalmente.")

print("\n--- FIN DE LA VALIDACIÓN ---")
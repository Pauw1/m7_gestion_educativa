# 🎓 Sistema de Gestión Educativa (Django ORM)

Este repositorio contiene la solución al **Ejercicio Grupal: Modelado de Relaciones en Django**. El proyecto simula el backend de una plataforma académica, implementando modelos relacionales complejos y validando la integridad referencial.

## 📋 Descripción del Desafío

El objetivo fue diseñar e implementar una base de datos escalable utilizando el ORM de Django, cubriendo los siguientes requerimientos:

1.  **Relación Uno a Muchos (1:N):** `Profesor` -> `Curso`. Incluye **borrado en cascada**.
2.  **Relación Muchos a Muchos (N:M):** `Estudiante` <-> `Curso`. Gestionada mediante una tabla intermedia (`Inscripcion`) con atributos extra (`nota`, `estado`).
3.  **Relación Uno a Uno (1:1):** `Estudiante` <-> `Perfil`. Para datos extendidos del usuario.

## 🛠️ Tecnologías

* Python 3.x
* Django
* SQLite (Base de datos por defecto)

## ⚙️ Instalación y Configuración

Sigue estos pasos para levantar el proyecto en local:

1.  **Clonar el repositorio:**
    ```bash
    git clone <https://github.com/Pauw1/m7_gestion_educativa.git>
    cd gestion-educativa-django
    ```

2.  **Crear entorno virtual:**
    ```bash
    python -m venv venv
    # Windows:
    venv\Scripts\activate
    # Mac/Linux:
    source venv/bin/activate
    ```

3.  **Instalar dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Aplicar migraciones:**
    Genera la base de datos SQLite con la estructura definida.
    ```bash
    python manage.py migrate
    ```

## 🧪 Cómo Ejecutar las Pruebas

Dado que el proyecto se centra en el backend y el modelado de datos, no cuenta con interfaz gráfica. La validación se realiza mediante scripts en la shell de Django.

### Pasos para validar:

1.  Abre la consola interactiva:
    ```bash
    python manage.py shell
    ```

2.  Copia y pega el siguiente script de validación para probar la creación de datos y el **borrado en cascada**:

    ```python
    from academico.models import Profesor, Curso, Estudiante, Inscripcion, Perfil

    # 1. Crear datos
    prof = Profesor.objects.create(nombre="Severus Snape", email="snape@hogwarts.edu")
    est = Estudiante.objects.create(nombre="Harry Potter", email="harry@magia.com")
    
    # Curso asignado al profesor
    curso = Curso.objects.create(nombre="Pociones", descripcion="Química Mágica", profesor=prof)
    
    # Inscripción (Tabla intermedia)
    Inscripcion.objects.create(estudiante=est, curso=curso, estado='ACTIVO', nota_final=7.0)
    
    print(f"Cursos antes de borrar: {Curso.objects.count()}")
    
    # 2. PRUEBA DE BORRADO EN CASCADA
    # Al borrar al profesor, el curso debe desaparecer, pero el estudiante debe persistir.
    prof.delete()
    
    print(f"Cursos después de borrar al profesor: {Curso.objects.count()} (Esperado: 0)")
    print(f"¿Existe el estudiante?: {Estudiante.objects.filter(nombre='Harry Potter').exists()} (Esperado: True)")
    ```

## 👥 Hecho por Paulina Rojas
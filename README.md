PROYECTO API REST DJANGO LIBRERIA

Tecnologías utilizadas
-Python 3.10+
-Django 4+
-Django REST Framework
-SQLite (por defecto)
-pytest / Django TestCase (pruebas unitarias)

⚙️ Instalación y configuración
1️⃣ Clonar el repositorio
git clone <tu-repo-url>
cd libreria

2️⃣ Crear entorno virtual e instalar dependencias
python -m venv env
env\Scripts\activate        # Windows

pip install -r requirements.txt

3️⃣ Aplicar migraciones
python manage.py makemigrations
python manage.py migrate

4️⃣ Crear superusuario (opcional)
python manage.py createsuperuser

5️⃣ Ejecutar el servidor
python manage.py runserver


Endpoints disponibles
Todos los endpoints están bajo:
/api/books/

Ejecutar pruebas:
python manage.py test
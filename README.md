

#### 1. Configuración y Base de Datos

Ejecuta estos comandos para  aplicar las migraciones:

```bash
# Crear los archivos de migración
python manage.py makemigrations libros

# Aplicar las migraciones a la base de datos
python manage.py migrate

# Ejecutar pytest para todas las pruebas
pytest

python manage.py runserver
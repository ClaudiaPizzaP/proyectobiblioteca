# 📚 Sistema de Gestión de Biblioteca — Django 5.x

Aplicación web completa para administrar libros, socios y préstamos.  
Stack: **Python 3.12+** · **Django 5.x** · **SQLite** · **Bootstrap 5**

---

## 🚀 Instrucciones paso a paso para macOS (con venv)

### 1. Prerrequisitos

Asegúrate de tener Python 3.10 o superior instalado:

```bash
python3 --version
# Debe mostrar Python 3.10+ 
```

Si no lo tienes, instálalo con Homebrew:

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
brew install python
```

---

### 2. Descomprimir y entrar al proyecto

```bash
unzip biblioteca_django.zip   # o como hayas obtenido el proyecto
cd biblioteca_django
```

---

### 3. Crear y activar el entorno virtual

```bash
python3 -m venv venv
source venv/bin/activate
```

Verás `(venv)` al inicio de tu terminal. Para desactivar más tarde: `deactivate`

---

### 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

Esto instala Django 5.x y sus dependencias.

---

### 5. Aplicar migraciones (crear la base de datos SQLite)

```bash
python manage.py migrate
```

Esto crea el archivo `db.sqlite3` con todas las tablas necesarias.

---

### 6. Crear superusuario para el panel de administración

```bash
python manage.py createsuperuser
```

Ingresa los datos que te pide (usuario, email, contraseña).

---

### 7. (Opcional) Cargar datos de ejemplo

```bash
python manage.py shell -c "
from biblioteca.models import Libro, Socio
Libro.objects.create(titulo='Cien años de soledad', autor='Gabriel García Márquez', isbn='978-0-06-112008-4', anio=1967)
Libro.objects.create(titulo='Don Quijote de la Mancha', autor='Miguel de Cervantes', isbn='978-84-376-0494-7', anio=1605)
Libro.objects.create(titulo='El amor en los tiempos del cólera', autor='Gabriel García Márquez', isbn='978-0-14-028823-7', anio=1985, disponible=False)
Socio.objects.create(nombre='María González', email='maria@ejemplo.com', telefono='+52 55 1234 5678')
Socio.objects.create(nombre='Carlos López', email='carlos@ejemplo.com', telefono='+52 55 9876 5432')
print('¡Datos de ejemplo creados!')
"
```

---

### 8. Ejecutar el servidor de desarrollo

```bash
python manage.py runserver
```

Abre tu navegador en: **http://127.0.0.1:8000**

---

## 🔗 URLs del sistema

| URL | Descripción |
|-----|-------------|
| `http://127.0.0.1:8000/` | Dashboard principal |
| `http://127.0.0.1:8000/libros/` | Lista de libros |
| `http://127.0.0.1:8000/socios/` | Lista de socios |
| `http://127.0.0.1:8000/prestamos/` | Lista de préstamos |
| `http://127.0.0.1:8000/admin/` | Panel de administración Django |

---

## 📁 Estructura del proyecto

```
biblioteca_django/
├── manage.py
├── requirements.txt
├── db.sqlite3                    ← se crea al hacer migrate
├── biblioteca_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── biblioteca/
    ├── models.py                 ← Libro, Socio, Prestamo
    ├── views.py                  ← Class-Based Views (CRUD)
    ├── forms.py                  ← Formularios con Bootstrap
    ├── urls.py                   ← Rutas de la app
    ├── admin.py                  ← Panel admin configurado
    ├── apps.py
    ├── migrations/
    │   └── 0001_initial.py
    └── templates/biblioteca/
        ├── base.html             ← Layout con sidebar
        ├── dashboard.html
        ├── libro_list.html
        ├── libro_detail.html
        ├── libro_form.html
        ├── socio_list.html
        ├── socio_detail.html
        ├── socio_form.html
        ├── prestamo_list.html
        ├── prestamo_detail.html
        ├── prestamo_form.html
        └── confirm_delete.html
```

---

## 🗄️ Modelos

### Libro
| Campo | Tipo | Descripción |
|-------|------|-------------|
| `titulo` | CharField(300) | Título del libro |
| `autor` | CharField(200) | Nombre del autor |
| `isbn` | CharField(20) | ISBN único |
| `anio` | PositiveIntegerField | Año de publicación |
| `disponible` | BooleanField | Si está disponible para préstamo |

### Socio
| Campo | Tipo | Descripción |
|-------|------|-------------|
| `nombre` | CharField(200) | Nombre completo |
| `email` | EmailField | Correo electrónico único |
| `telefono` | CharField(20) | Teléfono de contacto |
| `activo` | BooleanField | Si el socio está activo |

### Préstamo
| Campo | Tipo | Descripción |
|-------|------|-------------|
| `libro` | ForeignKey(Libro) | Libro prestado |
| `socio` | ForeignKey(Socio) | Socio que solicita el préstamo |
| `fecha_prestamo` | DateField | Fecha de inicio del préstamo |
| `fecha_devolucion` | DateField | Fecha esperada de devolución |
| `devuelto` | BooleanField | Si el libro fue devuelto |
| `notas` | TextField | Notas adicionales opcionales |

---

## ✨ Funcionalidades

- ✅ CRUD completo para Libros, Socios y Préstamos
- ✅ Búsqueda por texto en todas las listas
- ✅ Filtros por estado (disponible, activo, devuelto)
- ✅ Paginación (10 registros por página)
- ✅ Panel de administración Django configurado
- ✅ Marcado automático de libro como no disponible al crear préstamo
- ✅ Marcado automático como disponible al devolver
- ✅ Indicador visual de préstamos vencidos
- ✅ Historial de préstamos en detalle de libro y socio
- ✅ Bootstrap 5 + tipografía editorial (Playfair Display + DM Sans)
- ✅ Mensajes flash de confirmación

---

## 🛑 Solución de problemas frecuentes en macOS

**`python` no encontrado:** usa `python3` en su lugar.  
**Puerto ocupado:** cambia el puerto con `python manage.py runserver 8080`.  
**`ModuleNotFoundError: No module named 'django'`:** el venv no está activado — corre `source venv/bin/activate`.

📅 Gestor de Eventos

Aplicación web desarrollada en Django para administrar eventos y sus organizadores.
Permite crear, listar, actualizar y eliminar tanto eventos como organizadores.

⚙️ Requisitos

Python 3.10+

Django 5.x

Git

🚀 Instalación

Clona el repositorio:

git clone https://github.com/tu-usuario/eventos.git
cd eventos


Crea y activa un entorno virtual:

python -m venv venv
venv\Scripts\activate


Instala dependencias:

pip install django


Realiza las migraciones:

python manage.py makemigrations
python manage.py migrate


Ejecuta el servidor:

python manage.py runserver

📌 Funcionalidades

CRUD de Organizadores (crear, listar, editar, eliminar).

CRUD de Eventos (crear, listar, editar, eliminar).

Relación 1 organizador → N eventos.

Formularios con validación y estilos Bootstrap.

📂 Estructura básica del proyecto
eventos/
│── manage.py
│── eventos/        # Configuración principal
│── core/           # Aplicación principal (modelos, vistas, urls, templates)
│── templates/      # Archivos HTML
└── README.md

# BankPortal - Minimal Django Project


1. Create virtualenv and install requirements:


python -m venv venv
venv\Scripts\activate # on Windows
pip install -r requirements.txt


2. From project root run migrations:


python manage.py makemigrations
python manage.py migrate


3. Create a superuser (optional):


python manage.py createsuperuser


4. Run server:


python manage.py runserver


5. Open in browser:


http://127.0.0.1:8000/forex/
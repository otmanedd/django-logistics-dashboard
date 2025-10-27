# Django Logistics Dashboard

Ein interaktives Dashboard für Logistikdaten, erstellt mit Django.  

## Features
- Datenmodell für Lieferungen (`Shipment`)
- Admin-Interface zum Hinzufügen/Verwalten von Daten
- Frontend-Dashboard unter `/dashboard/`
- Sauberes MVC-Prinzip (Models, Views, Templates)
- Einfache Installation und Deployment

## Installation
1. Repository klonen:
```bash
git clone https://github.com/otmanedd/django-logistics-dashboard.git
cd django-logistics-dashboard
```
 ```
python3 -m venv venv
source venv/bin/activate
```
```
pip install django
```
```
python3 manage.py makemigrations
python3 manage.py migrate
```

```
python3 manage.py createsuperuser
```
```
python3 manage.py runserver
```

## Nutzung
Admin: http://127.0.0.1:8000/admin/
Dashboard: http://127.0.0.1:8000/dashboard/

# Location Search System 🇮🇳

A Django REST API that allows users to search for geographical 
locations (Cities/States) in India.

## How it works
- First searches in the local database
- If not found, falls back to an external data source
- Maintains a history of every valid search (SearchLog)

## Tech Stack
- Python
- Django & Django REST Framework

## API Endpoint
GET /api/location/search/?query=<location_name>

## Setup
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
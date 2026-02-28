# Payment Gateway

A Django-based payment gateway with Celery and Redis.

## Setup

1. Create virtual environment: `python -m venv venv`
2. Activate: `venv\Scripts\activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Migrate: `python manage.py migrate`

## Running

- Django: `python manage.py runserver`
- Celery: `celery -A payment_gateway worker -l info`
- Redis: `redis-server`

## Features

- Payment processing
- Async task handling
- REST API
- Admin interface
- Frontend app

## Admin

Access at `http://localhost:8000/admin/`

## Testing

```bash
python manage.py test
```

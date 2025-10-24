# Packrat Backend

A Django backend application using pipenv for dependency management.

## Setup

1. Install pipenv if you haven't already:
   ```bash
   pip install pipenv
   ```

2. Install dependencies:
   ```bash
   pipenv install
   ```

3. Activate the virtual environment:
   ```bash
   pipenv shell
   ```

4. Run database migrations:
   ```bash
   python manage.py migrate
   ```

5. Start the development server:
   ```bash
   python manage.py runserver
   ```

The application will be available at `http://127.0.0.1:8000/`

## Project Structure

- `packrat/` - Main Django project directory
- `core/` - Core Django app with basic views
- `manage.py` - Django management script
- `Pipfile` - pipenv dependencies
- `Pipfile.lock` - Locked dependency versions

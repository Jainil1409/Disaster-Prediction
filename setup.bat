@echo off
REM Setup script for Disaster Prediction System (Windows)

echo ================================
echo Disaster Prediction System Setup
echo ================================

REM Create virtual environment
echo Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

REM Run migrations
echo Running database migrations...
python manage.py makemigrations
python manage.py migrate

REM Create superuser
echo Creating superuser...
python manage.py createsuperuser

REM Collect static files
echo Collecting static files...
python manage.py collectstatic --noinput

echo ================================
echo Setup completed successfully!
echo ================================
echo.
echo To start the development server, run:
echo python manage.py runserver
echo.
echo Access the application at: http://127.0.0.1:8000
echo Admin panel at: http://127.0.0.1:8000/admin
pause

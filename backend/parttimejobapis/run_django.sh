echo "Installing requirements..."
python -m pip install -r requirements.txt

echo "Checking Django..."
python manage.py check

echo "Applying migrations..."
python manage.py migrate

echo "Creating sample data..."
python seed_data.py

echo "Starting Django server..."
python manage.py runserver
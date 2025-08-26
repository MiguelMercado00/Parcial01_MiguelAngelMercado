# Rionegro Flights Management

This Django web application is designed to manage flight information for the city of Rionegro. It includes features for registering flights, listing them, and displaying statistics on both national and international flights.

## Features

- **Register Flights**: Users can register new flights by providing necessary details such as name, type (National or International), and price.
- **List Flights**: A comprehensive list of all registered flights is available, formatted to highlight the flight type.
- **Flight Statistics**: Users can view statistics that include counts of national and international flights and the average price of national flights.

## Project Structure

```
rionegro_flights/
├── flights/
│   ├── migrations/
│   ├── templates/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── rionegro_flights/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── manage.py
└── README.md
```

## Setup Instructions

1. **Clone the Repository**: 
   ```
   git clone <repository-url>
   cd rionegro_flights
   ```

2. **Install Dependencies**: 
   Ensure you have Python and Django installed. You can install the required packages using:
   ```
   pip install -r requirements.txt
   ```

3. **Database Migration**: 
   Run the following command to apply migrations:
   ```
   python manage.py migrate
   ```

4. **Run the Development Server**: 
   Start the server using:
   ```
   python manage.py runserver
   ```

5. **Access the Application**: 
   Open your web browser and go to `http://127.0.0.1:8000/` to access the application.

## Usage

- Navigate to the home page to register new flights, view the list of flights, or check flight statistics.
- Use the provided forms and links to interact with the application.

## License

This project is licensed under the MIT License.
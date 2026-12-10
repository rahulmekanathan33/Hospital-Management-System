# Hospital Management System

A professional web-based Hospital Management System built with Flask, HTML, CSS, and SQLite database.

## Features

- **Dashboard**: Overview of hospital statistics
- **Patient Management**: Register and manage patient records
- **Doctor Management**: Add and manage doctor information
- **Appointment Scheduling**: Book and track appointments
- **Department Management**: Organize hospital departments
- **Billing System**: Generate and manage bills

## Project Structure

```
hospital_management_system/
├── templates/
│   └── index.html          # Main HTML file
├── static/
│   └── css/
│       └── style.css       # Professional CSS styling
├── app.py                  # Flask application (Port 5000)
├── api.py                  # API server with database (Port 5001)
└── README.md              # This file
```

## Installation & Setup

### Prerequisites
- Python 3.7+
- Flask
- Requests library

### Steps to Run

1. Install required packages:
```bash
pip install flask requests
```

2. Start the API server (Terminal 1):
```bash
python api.py
```
This will start the API server on http://127.0.0.1:5001

3. Start the Flask application (Terminal 2):
```bash
python app.py
```
This will start the web application on http://127.0.0.1:5000

4. Open your browser and visit:
```
http://127.0.0.1:5000
```

## Usage

- Navigate through different sections using the navigation menu
- Fill in forms to add new records
- View all records in tables
- Delete records using the delete button
- Dashboard automatically updates with current statistics

## Database

- SQLite database (hospital.db) is automatically created on first run
- Database includes tables for: patients, doctors, appointments, departments, and billing

## Design

- Clean white background with gradient accents
- Purple theme (#667eea to #764ba2)
- Responsive design for all screen sizes
- Modern UI with smooth animations
- Professional form layouts and tables

## Notes

- API server must be running before starting the Flask app
- Both servers need to run simultaneously
- Database file will be created automatically in the project directory

## License

Free to use for educational purposes.

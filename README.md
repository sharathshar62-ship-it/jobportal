# Job Portal Web Application Using Python Flask

## Project Title
Job Portal Web Application

## Description
This is a Python Flask-based Job Portal Web Application that allows users to view available job listings, see job details, and apply online using a simple application form. Applications are stored temporarily and can be extended to use a database.

## Features
- View a list of available jobs on the home page.
- Click on a job to see details and apply.
- Submit an online application form with Name and Email.
- Responsive and clean user interface using CSS.
- Easy to extend with database and admin features.

## Folder Structure
```
JobPortal/
├─ app.py                # Main Flask application
├─ requirements.txt      # Dependencies
├─ templates/            # HTML templates
│    ├─ index.html       # Home page / Job listings
│    └─ apply.html       # Job application form
└─ static/               # CSS / JS / Images
     └─ style.css        # Styling for the app
```

## Installation & Running
1. Clone or download the repository.
2. Install Flask:
```
pip install -r requirements.txt
```
3. Run the Flask app:
```
python app.py
```
4. Open a browser and visit:
```
http://127.0.0.1:5000/
```

## Usage
- Browse available jobs on the home page.
- Click "Apply Now" for any job.
- Fill in your name and email and submit the application.
- A confirmation message will appear after submission.

## Technologies Used
- Python 3.x
- Flask
- HTML & CSS

## Notes
- The applications are temporarily stored in a Python list.
- You can extend this project by integrating a database like SQLite or MySQL.
- Can be deployed on free platforms like Replit, PythonAnywhere, or Heroku.

## Author_-
Sharath Kumar

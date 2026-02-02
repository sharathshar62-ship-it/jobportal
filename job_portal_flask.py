# Corrected ready-to-use Python Flask Job Portal project with no syntax errors
# Folder structure:
# JobPortal/
# ├─ app.py
# ├─ requirements.txt
# ├─ templates/
# │    ├─ index.html
# │    └─ apply.html
# └─ static/
#      └─ style.css

# app.py
from flask import Flask, render_template, request

app = Flask(__name__)

# Sample Jobs List
jobs = [
    {"id": 1, "title": "Web Developer", "description": "Build websites using Python, HTML, CSS"},
    {"id": 2, "title": "Data Analyst", "description": "Analyze data and prepare reports"},
    {"id": 3, "title": "Digital Marketing", "description": "Manage online campaigns"},
]

applications = []  # Store submitted applications temporarily

@app.route('/')
def home():
    return render_template('index.html', jobs=jobs)

@app.route('/apply/<int:job_id>', methods=['GET', 'POST'])
def apply(job_id):
    job = next((job for job in jobs if job['id'] == job_id), None)
    if request.method == 'POST':
        name = request.form.get('name', '')
        email = request.form.get('email', '')
        applications.append({'job_id': job_id, 'name': name, 'email': email})
        return f"<h2>Application submitted for {job['title']}! Thank you, {name}.</h2>"
    return render_template('apply.html', job=job)

if __name__ == "__main__":
    app.run(debug=True)

# requirements.txt
Flask==2.3.2

# templates/index.html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Job Portal - Home</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>
    <h1>Job Portal</h1>
    <h2>Available Jobs</h2>
    <ul>
        {% for job in jobs %}
        <li>
            <strong>{{ job.title }}</strong><br>
            {{ job.description }}<br>
            <a href="{{ url_for('apply', job_id=job.id) }}">Apply Now</a>
        </li>
        {% endfor %}
    </ul>
</body>
</html>

# templates/apply.html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Apply for {{ job.title }}</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>
    <h1>Apply for Job</h1>
    <h2>{{ job.title }}</h2>
    <p>{{ job.description }}</p>
    <form method="POST">
        <label>Name:</label><br>
        <input type="text" name="name" required><br><br>

        <label>Email:</label><br>
        <input type="email" name="email" required><br><br>

        <button type="submit">Submit Application</button>
    </form>
</body>
</html>

# static/style.css
body {
    font-family: Arial, sans-serif;
    margin: 20px;
    background-color: #f5f5f5;
}

h1 {
    text-align: center;
    color: #333333;
}

h2 {
    color: #555555;
}

ul {
    list-style-type: none;
    padding: 0;
}

li {
    background-color: #ffffff;
    margin: 10px;
    padding: 15px;
    border-radius: 8px;
    box-shadow: 0 0 5px gray;
}

a {
    text-decoration: none;
    color: blue;
    font-weight: bold;
}

form input {
    padding: 5px;
    margin: 5px 0;
    width: 250px;
}

button {
    padding: 7px 15px;
    background-color: #28a745;
    color: white;
    border: none;
    border-radius: 5px;
    cursor: pointer;
}

button:hover {
    background-color: #218838;
}

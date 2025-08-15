# Flask Web Application with MySQL Integration

A fully functional **Flask** web application with **MySQL** connectivity, complete **frontend** and **backend**, user authentication, and a clean project structure.

---

## 🚀 Features
- **User Authentication**
  - Sign up with first name, last name, email, and password
  - Login with email & password validation
- **Database Connectivity**
  - MySQL used for storing and retrieving user data
  - Separate Python file (`student.py`) for database logic
- **Frontend**
  - HTML, CSS, JavaScript for responsive design
  - User-friendly forms and layouts
- **Backend**
  - Flask for routing and server-side logic
  - Jinja2 templating for dynamic content rendering

---

## 🛠 Tech Stack
- **Backend:** Python, Flask
- **Frontend:** HTML, CSS, JavaScript
- **Database:** MySQL
- **Templating:** Jinja2
- **Other:** Flask-WTF, MySQL Connector

---

## 📂 Project Structure
flask_project/
│
├── app.py # Main Flask application file
├── student.py # Database logic and queries
├── db.py #database connectivity
├── templates/ # HTML templates
│ ├── home.html
│ ├── sign_up.html
│ ├── login.html
│ └── ...
├── static/ # CSS, JS, images
│ ├── css/
│ ├── js/
│ └── images/
└── README.md # Documentation

## Requirements
Flask==2.3.3
Flask-WTF==1.2.1
mysql-connector-python==9.0.0
python-dotenv==1.0.1
WTForms==3.1.2

📜 License

This project is open-source and available under the MIT License.

---




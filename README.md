# 💼 Internship Application Management System

A web-based Internship Application Management System developed using **Python Flask and MySQL**. The main aim of this project is to make the internship recruitment process easier by managing applicant registration, authentication, and HR-related activities through a single platform.

I'm building this project step by step, focusing on backend development, database connectivity, authentication, and application security.

## 📌 Project Overview

The Internship Application Management System provides a platform where applicants and HR managers can access different functionalities based on their roles.

The project follows a modular structure using Flask Blueprints, separate controllers, models, and database integration.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| MySQL | Database management |
| Flask-SQLAlchemy | Database ORM |
| PyMySQL | MySQL connectivity |
| HTML5 | Frontend structure |
| CSS3 | Styling |
| Werkzeug | Password hashing |
| python-dotenv | Environment configuration |
| Git & GitHub | Version control |

## ✨ Features

### ✅ Implemented Features

- Flask application setup and configuration.
- MySQL database connectivity.
- Database integration using SQLAlchemy and PyMySQL.
- Applicant registration.
- User login and logout.
- Password hashing using Werkzeug.
- Password verification during login.
- Session management.
- Role-based authentication.
- Separate Applicant and HR dashboards.
- Registration and login input validation.
- User information handling, including name, email, and qualification.
- Custom 404 error page.
- Environment variable configuration using `.env`.
- Modular application structure using Flask Blueprints.

### 🚧 Planned Features

- Internship posting and management.
- Applicants can browse available internships.
- Online internship application submission.
- Resume upload functionality.
- Application status tracking.
- HR application review system.
- Accept or reject internship applications.
- Admin dashboard and user management.
- Improved search and filtering.
- Additional security and validation improvements.
- Responsive user interface.

## 📁 Project Structure

```text
-Internship-Application-Management/
│
├── controllers/
│   ├── auth_controller.py
│   ├── db_controller.py
│   ├── applicant_controller.py
│   ├── hr_controller.py
│   └── main_controller.py
│
├── database/
│
├── models/
│
├── static/
│   └── css/
│
├── templates/
│   ├── login.html
│   ├── register.html
│   ├── applicant_dashboard.html
│   ├── hr_dashboard.html
│   └── 404.html
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

*The structure may change as new modules and features are added.*

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/ShreyasSwasti/-Internship-Application-Management.git
```

### 2. Navigate to the Project Directory

```bash
cd -Internship-Application-Management
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure MySQL Database

Open MySQL and create the database:

```sql
CREATE DATABASE internship_db;
```

### 6. Configure Environment Variables

Create a `.env` file in the root directory and configure your database credentials:

```env
SECRET_KEY=your_secret_key

MYSQL_USER=root
MYSQL_PASSWORD=your_mysql_password
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_DATABASE=internship_db
```

Replace the database credentials with your local MySQL configuration.

**Important:** Never upload your `.env` file or database passwords to GitHub.

### 7. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5001
```

## 🔐 Security

Security is an important part of this project. The current implementation includes:

- Password hashing using `generate_password_hash()`.
- Password verification using `check_password_hash()`.
- Session management.
- Role-based authentication.
- Input validation.
- Environment variables for sensitive configuration.
- Database integration through SQLAlchemy.

Further security improvements will be added as development continues.

## 🎯 Project Goals

Through this project, I want to improve my practical understanding of:

- Python Flask development.
- Backend application architecture.
- MySQL database management.
- SQLAlchemy ORM.
- User authentication and authorization.
- Session handling.
- Web application security.
- Git and GitHub collaboration.
- Building real-world web applications.

## 🚀 Future Improvements

Some improvements I plan to work on:

- Complete internship application workflow.
- Resume and document uploads.
- Application status notifications.
- Advanced HR management features.
- Better dashboard UI.
- Improved validation and error handling.

## 👨‍💻 Developer

**Shreyas Swasti**

- GitHub: [@ShreyasSwasti](https://github.com/ShreyasSwasti)

## 📌 Project Status

**Currently under development.**

I'm continuously working on adding new features, improving the backend structure, fixing issues, and learning through practical implementation.

---

⭐ If you find this project interesting, feel free to explore the repository and share suggestions!


this project has not completed , for alternative checkout another repository in my profile

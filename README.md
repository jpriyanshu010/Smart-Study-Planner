# 📚 Smart Study Planner — StudyFlow

A web-based study planner designed to help students organize academic tasks, manage deadlines, and track their task completion progress. Built using Flask, Python, MySQL, HTML, CSS, and JavaScript.

## 🚀 Features

- Add new study tasks
- Organize tasks by subject
- Set deadlines for tasks
- View all study tasks on the dashboard
- Mark tasks as completed or pending
- Delete tasks
- Store task data permanently in MySQL
- Sort tasks by due date

## 🛠️ Tech Stack

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python, Flask
- **Database:** MySQL
- **Database Connector:** MySQL Connector/Python

## 📂 Project Structure

```text
smart_study_planner/
│
├── app.py
├── database.sql
├── requirements.txt
├── README.md
│
├── static/
│   ├── style.css
│   └── script.js
│
└── templates/
    └── index.html
```

## 🗄️ Database

Database name: `smart_study_planner`

Table name: `tasks`

| Column | Data Type | Description |
|---|---|---|
| id | INT | Unique task ID |
| title | VARCHAR(100) | Task title |
| subject | VARCHAR(50) | Subject name |
| due_date | DATE | Task deadline |
| completed | BOOLEAN | Task completion status |

## 🔄 SQL Operations

The project uses SQL CRUD operations:

- **CREATE** – Create the tasks table
- **INSERT** – Add new study tasks
- **SELECT** – Retrieve and display tasks
- **UPDATE** – Change task completion status
- **DELETE** – Remove tasks from the database

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/smart-study-planner.git
```

### 2. Navigate to the project folder

```bash
cd smart-study-planner
```

### 3. Install dependencies

```bash
pip install flask mysql-connector-python
```

### 4. Create the MySQL database

Open MySQL Workbench and execute the SQL commands in `database.sql`.

### 5. Configure database connection

Update the MySQL connection settings in `app.py` with your local database credentials.

### 6. Run the application

```bash
python app.py
```

### 7. Open in browser

```text
http://127.0.0.1:5000
```

## 📌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Load homepage |
| GET | `/api/tasks` | Retrieve all tasks |
| POST | `/api/tasks` | Add a new task |
| PATCH | `/api/tasks/<task_id>` | Update task completion status |
| DELETE | `/api/tasks/<task_id>` | Delete a task |

## 🎯 Project Objective

The objective of this project is to help students manage their academic activities efficiently by organizing tasks, tracking deadlines, and monitoring completion status through a simple web dashboard.

## 👨‍💻 Project Type

Academic Project | Full-Stack Web Development

---

⭐ If you find this project useful, feel free to explore it.

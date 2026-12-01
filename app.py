
from flask import Flask, render_template, request, jsonify
import mysql.connector
from mysql.connector import Error
from datetime import datetime

app = Flask(__name__)



DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "software@123",
    "database": "smart_study_planner"
}



def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)




@app.route("/")
def home():
    return render_template("index.html")




@app.route("/api/tasks", methods=["GET"])
def get_tasks():

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute("""
            SELECT id, title, subject, due_date, completed
            FROM tasks
            ORDER BY due_date ASC
        """)

        tasks = cursor.fetchall()

        
        for task in tasks:
            task["due_date"] = task["due_date"].isoformat()
            task["completed"] = bool(task["completed"])

        return jsonify(tasks)

    except Error as e:
        return jsonify({"error": str(e)}), 500

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()




@app.route("/api/tasks", methods=["POST"])
def add_task():

    data = request.get_json(silent=True) or {}

    title = data.get("title", "")
    subject = data.get("subject", "")
    due_date = data.get("due_date", "")

    if not all(isinstance(x, str) for x in (title, subject, due_date)):
        return jsonify({"error": "Invalid input"}), 400

    title = title.strip()
    subject = subject.strip()

    if not title or not subject or not due_date:
        return jsonify({"error": "Please fill all fields"}), 400

    if len(title) > 100 or len(subject) > 50:
        return jsonify({"error": "Title or subject is too long"}), 400

    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        return jsonify({"error": "Invalid date format"}), 400

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO tasks (title, subject, due_date)
            VALUES (%s, %s, %s)
        """, (title, subject, due_date))

        connection.commit()

        new_task_id = cursor.lastrowid

        return jsonify({
            "message": "Task added successfully",
            "id": new_task_id
        }), 201

    except Error as e:
        return jsonify({"error": str(e)}), 500

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()




@app.route("/api/tasks/<int:task_id>", methods=["PATCH"])
def update_task(task_id):

    data = request.get_json(silent=True) or {}
    completed = data.get("completed")

    if type(completed) is not bool:
        return jsonify({"error": "Invalid completion status"}), 400

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE tasks
            SET completed = %s
            WHERE id = %s
        """, (completed, task_id))

        connection.commit()

        if cursor.rowcount == 0:
            cursor.execute(
                "SELECT id FROM tasks WHERE id = %s",
                (task_id,)
            )

            if not cursor.fetchone():
                return jsonify({"error": "Task not found"}), 404

        return jsonify({
            "message": "Task status updated successfully"
        })

    except Error as e:
        return jsonify({"error": str(e)}), 500

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()




@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM tasks
            WHERE id = %s
        """, (task_id,))

        connection.commit()

        if cursor.rowcount == 0:
            return jsonify({"error": "Task not found"}), 404

        return jsonify({
            "message": "Task deleted successfully"
        })

    except Error as e:
        return jsonify({"error": str(e)}), 500

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()




if __name__ == "__main__":
    app.run(debug=True)

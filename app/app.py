
from flask import Flask, request, jsonify, render_template
import mysql.connector
import time


app = Flask(__name__)

# Wait for MySQL to start
time.sleep(10)

# Database connection
conn = mysql.connector.connect(
    host="db",   # service name from docker-compose
    user="root",
    password="root",
    database="student_db"
)

cursor = conn.cursor()

# Create table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    roll_no VARCHAR(20),
    marks INT
)
""")

# Home route
@app.route('/')
def home():
    return "Student DB Connected 🚀"

# Add student
@app.route('/add', methods=['POST'])
def add_student():
    data = request.json
    name = data['name']
    roll = data['roll_no']
    marks = data['marks']

    cursor.execute(
        "INSERT INTO students (name, roll_no, marks) VALUES (%s, %s, %s)",
        (name, roll, marks)
    )
    conn.commit()

    return jsonify({"message": "Student added successfully"})

# View students
@app.route('/students', methods=['GET'])
def get_students():
    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()

    result = []
    for row in data:
        result.append({
            "id": row[0],
            "name": row[1],
            "roll_no": row[2],
            "marks": row[3]
        })

    return jsonify(result)

@app.route('/update/<int:id>', methods=['PUT'])
def update_student(id):
    data = request.json
    name = data['name']
    roll = data['roll_no']
    marks = data['marks']

    cursor.execute(
        "UPDATE students SET name=%s, roll_no=%s, marks=%s WHERE id=%s",
        (name, roll, marks, id)
    )
    conn.commit()

    return jsonify({"message": "Student updated successfully"})

@app.route('/delete/<int:id>', methods=['DELETE'])
def delete_student(id):
    cursor.execute("DELETE FROM students WHERE id=%s", (id,))
    conn.commit()

    return jsonify({"message": "Student deleted successfully"})

@app.route('/ui')
def ui():
    return render_template("index.html")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
import grades
from flask import Flask, render_template_string, request, redirect, jsonify

app = Flask(__name__)

students = []

@app.route('/')
def index():
    return render_template_string('''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Student Records</title>
        </head>
        <body>
            <h1>Student Records</h1>
            <form method="post">
                <label for="name">Name:</label>
                <input type="text" id="name" name="name"><br><br>
                <label for="grade">Grade:</label>
                <input type="number" id="grade" name="grade"><br><br>
                <input type="submit" value="Add Student">
            </form>
            <h2>Student Records</h2>
            <table border="1">
                <tr>
                    <th>ID</th>
                    <th>Name</th>
                    <th>Grade</th>
                    <th>Delete</th>
                </tr>
                {% for student in students %}
                <tr>
                    <td>{{ student["id"] }}</td>
                    <td>{{ student["name"] }}</td>
                    <td>{{ student["grade"] }}</td>
                    <td><a href="/delete/{{ student["id"] }}">Delete</a></td>
                </tr>
                {% endfor %}
            </table>
            <h2>Average Grade:</h2>
            <p>{{ average_grade }}</p>
            <h2>Highest Grade:</h2>
            <p>{{ highest_grade }}</p>
            <h2>Number of Students:</h2>
            <p>{{ number_of_students }}</p>
            <h2>Passed Students:</h2>
            <p>{{ passed_students }}</p>
            <h2>Failed Students:</h2>
            <p>{{ failed_students }}</p>
        </body>
        </html>
    ''')

@app.route('/', methods=['POST'])
def add_student():
    name = request.form['name']
    grade = request.form['grade']
    try:
        grade = int(grade)
        if not name or grade < 0 or grade > 100:
            return "Invalid input. Please enter a valid name and grade between 0 and 100."
        students.append({"id": len(students) + 1, "name": name, "grade": grade})
        return redirect('/')
    except ValueError:
        return "Invalid input. Please enter a valid grade."

@app.route('/delete/<int:id>')
def delete_student(id):
    global students
    students = [student for student in students if student["id"] != id]
    return redirect('/')

@app.route('/calculate_average')
def calculate_average():
    if not students:
        return "No students registered."
    average_grade = sum(student["grade"] for student in students) / len(students)
    return f"Average Grade: {average_grade:.2f}"

@app.route('/calculate_highest')
def calculate_highest():
    if not students:
        return "No students registered."
    highest_grade = max(student["grade"] for student in students)
    return f"Highest Grade: {highest_grade}"

@app.route('/calculate_number_of_students')
def calculate_number_of_students():
    return f"Number of Students: {len(students)}"

@app.route('/calculate_passed')
def calculate_passed():
    passed_students = sum(1 for student in students if grades.get_status(student["grade"]) == "Passed")
    return f"Passed Students: {passed_students}"

@app.route('/calculate_failed')
def calculate_failed():
    failed_students = sum(1 for student in students if grades.get_status(student["grade"]) == "Failed")
    return f"Failed Students: {failed_students}"

@app.route('/api/students')
def api_students():
    return jsonify(students)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

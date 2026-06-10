from flask import Flask, request, jsonify

app = Flask(__name__)

students = [
    {
        "id": 1,
        "name": "Rahul",
        "age": 20
    }
]

courses = [
    {
        "id": 101,
        "name": "MERN Stack",
        "duration": "6 Months"
    }
]

trainers = [
    {
        "id": 201,
        "name": "Arun",
        "specialization": "Full Stack Development"
    }
]

# Route 1
@app.route('/student', methods=['GET'])
def get_students():
    return jsonify(students)

# Route 2
@app.route('/course', methods=['GET'])
def get_courses():
    return jsonify(courses)

# Route 3
@app.route('/trainer', methods=['GET'])
def get_trainers():
    return jsonify(trainers)

# Route 4
@app.route('/add-student', methods=['POST'])
def add_student():
    data = request.get_json()
    students.append(data)

    return jsonify({
        "message": "Student added successfully",
        "student": data
    }), 201

if __name__ == '__main__':
    app.run(debug=True)
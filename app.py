from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # This allows your frontend to communicate with the backend

@app.route('/calculate', methods=['POST'])
def calculate_profile():
    print("Headers:",request.headers)
    print("Data received:",request.data)
    data = request.get_json()
    if not data:
        return jsonify({'error':'Invalid JSON or Content-Type header missing.'}),400

    # Extract the competency scores
    communication = data.get('communication')
    problem_solving = data.get('problemSolving')
    leadership = data.get('leadership')
    technical = data.get('technical')

    # Basic validation to ensure all fields are present
    if communication is None or problem_solving is None or leadership is None or technical is None:
        return jsonify({'error': 'All fields are required.'}), 400

    # Calculate the total score
    total = communication + problem_solving + leadership + technical

    # Determine the profile level based on the total score
    if total >= 35:
        profile = 'Expert'
    elif total >= 25:
        profile = 'Proficient'
    elif total >= 15:
        profile = 'Intermediate'
    else:
        profile = 'Beginner'

    # Return the result as JSON
    return jsonify({
        'total': total,
        'profile': profile
    })

if __name__ == '__main__':
    app.run(debug=True,port=5000)
from flask import Blueprint, jsonify
from app.models import Incident

main = Blueprint('main', __name__)

@main.route('/')
def home():
    return "Rail Safety Platform Running"

@main.route('/incidents')
def incidents():
    sample_data = [
        {
            "id": 1,
            "title": "Chatsworth Collision",
            "location": "California",
            "description": "Human error and signaling failure."
        }
    ]

    return jsonify(sample_data)


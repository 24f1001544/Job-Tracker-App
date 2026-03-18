from flask import request, jsonify, Blueprint
from flask_security import utils, hash_password, current_user, login_user, logout_user
from database import db
from models import User

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({'message': 'Email and password are required'}), 400

    from app import user_datastore
    if user_datastore.find_user(email=email):
        return jsonify({'message': 'User already exists'}), 400

    user_datastore.create_user(email=email, password=hash_password(password))
    db.session.commit()
    
    return jsonify({'message': 'User registered successfully'}), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    from app import user_datastore
    user = user_datastore.find_user(email=email)

    if user and utils.verify_password(password, user.password):
        login_user(user)
        # Flask-Security token generation
        token = user.get_auth_token()
        return jsonify({'token': token, 'email': user.email, 'id': user.id}), 200

    return jsonify({'message': 'Invalid credentials'}), 401

@auth_bp.route('/logout', methods=['POST'])
def logout():
    logout_user()
    return jsonify({'message': 'Logged out successfully'}), 200

from flask import Blueprint, jsonify

user_routes_bp = Blueprint('users_routes', __name__)

@user_routes_bp.route('/users', methods=['POST'])
def registry_user():
    return jsonify({"message": "User registered successfully"}), 201

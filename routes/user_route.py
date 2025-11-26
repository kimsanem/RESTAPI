from flask import Blueprint
from flask_restful import Api

user_route = Blueprint('user_route', __name__)
api = Api(user_route)
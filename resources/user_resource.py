from flask import make_response
from flask_restful import Resource

class userResource(Resource):
    def get(self, user_id):
        return {"user_id": user_id, "name": "John Doe"}
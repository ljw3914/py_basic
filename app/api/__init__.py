

from flask import Blueprint, request, g
from common.utils.token import verify_token

api_blueprint = Blueprint('api', __name__, url_prefix='/api')




from .auth import *

@api_blueprint.before_request
def before_request():
    token = request.headers.get('Authorization')
    if token:
        check_token = verify_token(token)
        print(check_token)
        g.uid = check_token.get('sub')

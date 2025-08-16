#!/root/usr/env python
# -*- coding: utf-8 -*-
'''
@project: beginning
@file: token.py
@author: ljw
@date: 2025/8/15 17:16
'''
import datetime

import jwt
from datetime import timezone

SECRET_KEY = 'LJW888'

def generate_token(uid):
    payload = {
        'sub': str(uid),
        'iat': datetime.datetime.now(tz=timezone.utc),
        'exp': datetime.datetime.now(tz=timezone.utc) + datetime.timedelta(hours=24)
    }
    return jwt.encode(payload, key=SECRET_KEY, algorithm='HS256')

def verify_token(token):
    try:
        return jwt.decode(jwt=token, key=SECRET_KEY, algorithms='HS256')
    except jwt.ExpiredSignatureError as e:
        return e
    except jwt.InvalidTokenError as e:
        return e


if __name__ == '__main__':
    generate_token(1)


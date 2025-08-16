#!/root/usr/env python
# -*- coding: utf-8 -*-
'''
@project: beginning
@file: output.py
@author: ljw
@date: 2025/8/15 17:16
'''
from flask import jsonify

def output(code=0, message='message', data=None):
    if not data:
        data = []
    return jsonify({
        'code': code,
        'message': message,
        'data': data
    })

def success(code=0, message='success', data=None):
    return output(code, message, data)

def fail(code=1, message='fail', data=None):
    return output(code, message, data)
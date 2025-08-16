#!/root/usr/env python
# -*- coding: utf-8 -*-
'''
@project: beginning
@file: redis_cilent.py
@author: ljw
@date: 2025/8/15 17:12
'''
import redis

r = redis.Redis(host='localhost', port=6379, db=0)
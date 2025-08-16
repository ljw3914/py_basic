#!/root/usr/env python
# -*- coding: utf-8 -*-
'''
@project: beginning
@file: captcha_utils.py
@author: ljw
@date: 2025/8/15 17:16
'''
import random
import string
from captcha.image import ImageCaptcha
import uuid
import io
import base64

def generate_captcha():
    """
    生成验证码图片及相关信息
    :return: dict，包括 captcha_id、验证码文本、图片字节流 base64 编码
    """
    image = ImageCaptcha(width=160, height=60)
    captcha_text = ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))
    captcha_id = str(uuid.uuid4())

    # 生成图片并转为 base64
    image_data = image.generate(captcha_text)
    image_bytes = io.BytesIO(image_data.read())
    base64_image = base64.b64encode(image_bytes.getvalue()).decode()

    return {
        'captcha_id': captcha_id,
        'captcha_text': captcha_text.upper(),
        'image_base64': f'data:image/png;base64,{base64_image}'
    }
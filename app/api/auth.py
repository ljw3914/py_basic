from flask import request, jsonify
import bcrypt
# from common.models import db
# from common.models.member import Member
from common.utils.output import fail, success
from common.utils.token import generate_token
from common.utils.captcha_utils import generate_captcha
from . import api_blueprint
from common.service.redis_cilent import r

@api_blueprint.route('/auth/captcha', methods=['GET'])
def get_captcha():
    captcha = generate_captcha()
    captcha_id = captcha['captcha_id']
    captcha_text = captcha['captcha_text']
    image_base64 = captcha['image_base64']

    # 存入 Redis（过期时间 5 分钟）
    r.setex(f"captcha:{captcha_id}", 300, captcha_text)

    return success(data={
        'captcha_id': captcha_id,
        'image_base64': image_base64
    })

@api_blueprint.route('/auth/register', methods=['POST'])
def user_register():
    data = request.get_json()
    email = data.get('email', None)
    password = data.get('password', None)
    password_confirm = data.get('password_confirm', None)
    name = data.get('name', None)
    captcha_input = data.get('captcha', '')
    captcha_id = data.get('captcha_id', '')
    real_captcha = r.get(f"captcha:{captcha_id}")

    if not email:
        return fail(message='请输入邮箱')
    if password != password_confirm:
        return fail(message='两次密码不正确')
    if not real_captcha:
        return fail(message='验证码已过期')
    if real_captcha.decode().lower() != captcha_input.lower():
        return fail(message='验证码错误')
    check_email = Member.query.filter_by(email=email).first()
    if check_email:
        return fail(message='该邮箱已存在')



    hashed_password = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    user_model = Member(
        email=email,
        password=hashed_password,
        name=name
    )

    db.session.add(user_model)
    db.session.commit()

    return success(message='注册成功')

@api_blueprint.route('/auth/login', methods=['POST'])
def user_login():
    data = request.get_json()
    email = data.get('email', None)
    password = data.get('password', None)
    captcha_input = data.get('captcha', '')
    captcha_id = data.get('captcha_id', '')
    real_captcha = r.get(f"captcha:{captcha_id}")
    print(captcha_input, real_captcha.decode())
    check_email = Member.query.filter_by(email=email).first()
    if not check_email:
        return fail(message='邮箱或密码错误')
    if not bcrypt.checkpw(password.encode(), check_email.password.encode()):
        return fail(message='邮箱或密码错误')
    if not real_captcha:
        return fail(message='验证码已过期')
    if real_captcha.decode().lower() != captcha_input.lower():
        return fail(message='验证码错误')

    token = generate_token(check_email.id)

    return success(code=0, message='登录成功', data={
        'token': token,
        'user_info': check_email.to_dict()
    })



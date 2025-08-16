from flask import Flask, request
from .api import api_blueprint
# from common.models import db
import logging
from logging.handlers import TimedRotatingFileHandler
import datetime
import os


from flask_cors import CORS



# 图书管理系统
# 设计一个用于管理图书馆藏书和借阅的系统，支持用户注册、借书、还书等功能。
def configure_logging(app):
    # 删除之前的日志处理器
    for handler in app.logger.handlers[:]:
        app.logger.removeHandler(handler)
    current_date = datetime.datetime.now()
    current_month = current_date.strftime('%Y-%m')
    current_day = current_date.strftime('%Y-%m-%d')

    # 获取日志文件夹路径
    log_folder_base = app.config.get('LOG_FOLDER', 'logs')
    log_level = app.config.get('LOG_LEVEL', logging.DEBUG)

    # 创建日志文件夹
    log_folder = os.path.join(log_folder_base, current_month)
    log_file = os.path.join(log_folder, f'{current_day}.log')

    # 如果没有文件就创建
    if not os.path.exists(log_folder):
        os.makedirs(log_folder)
    # 创建日志处理器
    log_handler = TimedRotatingFileHandler(
        log_file,
        when='midnight',
        interval=1,
        backupCount=30,
        encoding='utf-8'
    )
    # 设置日志等级
    log_handler.setLevel(log_level)
    log_handler.setFormatter(logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s'
    ))

    # 控制台日志处理器
    console_handler = logging.StreamHandler()
    console_handler.setLevel(log_level)
    console_handler.setFormatter(logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s'
    ))

    if not app.logger.handlers:
        app.logger.addHandler(log_handler)
        app.logger.addHandler(console_handler)

    app.logger.setLevel(log_level)

def create_app(config=None):
    if not config:
        import config

    app = Flask(__name__)
    app.config.from_object(config)
    # db.init_app(app)
    app.register_blueprint(api_blueprint)
    configure_logging(app)
    app.logger.info("Flask 应用已初始化完成")
    CORS(
        app,
        supports_credentials=False,
        allow_headers=[
            "Content-Type",
            "Authorization",
            "lang",
            "captcha-id",
            "x-requested-with",
            "Access-Control-Allow-Origin",
            "referer",
            "user-agent",
        ],
        expose_headers=["Captcha-Id"],
    )
    @app.before_request
    def before_request():
        print(request.method)
        if request.method in ['POST', 'PUT']:
            content = request.get_json(silent= True)
        else:
            content = request.args
        app.logger.warn(f'Endpoint: {request.endpoint}, Path: {request.path}, Method: {request.method}, Content: {content}')

    return app

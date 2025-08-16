from flask import jsonify

from app import create_app

# 图书管理系统
# 设计一个用于管理图书馆藏书和借阅的系统，支持用户注册、借书、还书等功能。
app = create_app()

@app.route('/')
def route_map():
    routes = []
    for rule in app.url_map.iter_rules():
        routes.append({
            rule.endpoint: rule.rule
        })

    return jsonify(routes)


if __name__ == '__main__':
    app.run(debug=True)
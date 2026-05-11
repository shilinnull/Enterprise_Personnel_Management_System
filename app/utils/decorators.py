from functools import wraps
from flask import abort, jsonify
from flask_login import current_user


def admin_required(f):
    """Require admin permission level (1)."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            return jsonify({'code': 1, 'msg': '未登录', 'url': '/views/user/login.html'}), 401
        if current_user.permission_level != 1:
            return jsonify({'code': 1, 'msg': '权限不足'}), 403
        return f(*args, **kwargs)
    return decorated_function


def login_required_api(f):
    """Require login for API endpoints, return JSON on failure."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            return jsonify({'code': 1, 'msg': '未登录', 'url': '/views/user/login.html'}), 401
        return f(*args, **kwargs)
    return decorated_function

import hashlib
from datetime import datetime

from flask import Blueprint, request, render_template, redirect, url_for, jsonify
from flask_login import login_user, logout_user, login_required, current_user

from config import Config
from app.models.user import User
from app.utils.rsa_utils import decrypt_data
from app.utils.response import layui_table_response, layui_error_response, layui_success_response
from app.utils.decorators import admin_required
from app.extensions import db

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Handle login - GET renders form, POST processes login.

    Matches original Java LoginServlet.login() logic:
    1. Decrypt username/password with RSA private key
    2. Hash password with MD5
    3. Verify against database
    4. Set session user
    """
    if request.method == 'GET':
        if current_user.is_authenticated:
            if current_user.permission_level == 1:
                return redirect(url_for('manage_index'))
            return redirect(url_for('employee_index'))
        msg = request.args.get('msg', '')
        return render_template('user/login.html', msg=msg)

    # POST: handle login
    encrypted_username = request.form.get('username', '')
    encrypted_password = request.form.get('password', '')
    usertype = request.form.get('usertype', '1')

    if not encrypted_username or not encrypted_password:
        return render_template('user/login.html', msg='请输入账号和密码')

    try:
        private_key_path = Config.RSA_PRIVATE_KEY_PATH
        username = decrypt_data(encrypted_username, private_key_path)
        password = decrypt_data(encrypted_password, private_key_path)
    except Exception as e:
        return render_template('user/login.html', msg='解密失败，请重试')

    # Hash password with MD5 matching MySQL MD5()
    md5_password = hashlib.md5(password.encode('utf-8')).hexdigest()

    # Query user
    user = User.query.filter_by(
        username=username,
        user_password=md5_password,
        permission_level=int(usertype)
    ).first()

    if user:
        # Update login time
        user.login_time = datetime.now()
        db.session.commit()

        login_user(user)
        if user.permission_level == 1:
            return redirect(url_for('manage_index'))
        else:
            return redirect(url_for('employee_index'))

    return render_template('user/login.html', msg='账号或密码错误')


@auth_bp.route('/logout', methods=['GET'])
@login_required
def logout():
    """Handle logout."""
    logout_user()
    return redirect(url_for('auth.login'))


@auth_bp.route('/public-key', methods=['GET'])
def public_key():
    """Return RSA public key for JSEncrypt.

    Matches original RSAServlet.getKey().
    The public key is stored as single-line base64 (no PEM headers).
    """
    try:
        with open(Config.RSA_PUBLIC_KEY_PATH, 'r') as f:
            pub_key = f.read().strip()
        return jsonify({'public_key': pub_key})
    except Exception as e:
        return jsonify({'msg': f'public key file not found: {e}'}), 500


# --- User management (originally in LoginServlet) ---

@auth_bp.route('/users', methods=['GET', 'POST'])
@admin_required
def query_all_user():
    """Query all users. Originally LoginServlet.queryAllUser."""
    users = User.query.all()
    return layui_table_response([u.to_dict() for u in users])


@auth_bp.route('/users/add', methods=['POST'])
@admin_required
def add_user():
    """Add user. Originally LoginServlet.insertUser."""
    # Support both field naming conventions
    username = request.form.get('user_name') or request.form.get('username')
    password = request.form.get('user_password') or request.form.get('password')
    permission_level = request.form.get('permission') or request.form.get('permission_level', '0')
    employee_id = request.form.get('emp_id') or request.form.get('employee_id', type=int)

    if not username or not password:
        return layui_error_response('用户名和密码不能为空')

    existing = User.query.filter_by(username=username).first()
    if existing:
        return layui_error_response('用户名已存在')

    md5_pwd = hashlib.md5(password.encode('utf-8')).hexdigest()
    user = User(
        username=username,
        user_password=md5_pwd,
        permission_level=int(permission_level),
        employee_id=int(employee_id) if employee_id else None,
    )
    db.session.add(user)
    db.session.commit()
    return layui_success_response()


@auth_bp.route('/users/delete', methods=['POST'])
@admin_required
def delete_user():
    """Delete user. Originally LoginServlet.deleteById."""
    user_id = request.form.get('user_id', type=int)
    user = User.query.get(user_id)
    if not user:
        return layui_error_response('用户不存在')
    db.session.delete(user)
    db.session.commit()
    return layui_success_response()


@auth_bp.route('/users/update', methods=['POST'])
@admin_required
def update_user():
    """Update user. Originally LoginServlet.updateUser."""
    # Support both field naming conventions
    user_id = request.form.get('user_id', type=int)
    user = User.query.get(user_id)
    if not user:
        return layui_error_response('用户不存在')

    username = request.form.get('user_name') or request.form.get('username')
    password = request.form.get('user_password') or request.form.get('password')
    permission_level = request.form.get('permission') or request.form.get('permission_level')
    employee_id = request.form.get('emp_id') or request.form.get('employee_id', type=int)

    if username:
        user.username = username
    if password:
        user.user_password = hashlib.md5(password.encode('utf-8')).hexdigest()
    if permission_level is not None and permission_level:
        user.permission_level = int(permission_level)
    if employee_id is not None:
        user.employee_id = int(employee_id) if employee_id else None

    db.session.commit()
    return layui_success_response()

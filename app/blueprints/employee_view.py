from datetime import datetime, time

from flask import Blueprint, request, jsonify
from flask_login import current_user

from app.models.employee import Employee
from app.models.attendance import Attendance
from app.models.salary import Salary
from app.utils.decorators import login_required_api
from app.utils.response import layui_table_response, layui_error_response, layui_success_response
from app.extensions import db

employee_view_bp = Blueprint('employee_view', __name__)


@employee_view_bp.route('/profile', methods=['GET', 'POST'])
@login_required_api
def query_all_data():
    """Get employee profile for self-service portal.

    Originally EmployeeViewServlet.queryAllData.
    Employee views their own data + latest salary from employee_view.
    """
    if not current_user.employee_id:
        return layui_error_response('未关联员工信息')

    employee = Employee.query.get(current_user.employee_id)
    if not employee:
        return layui_error_response('员工信息不存在')

    # Get latest salary
    latest_salary = Salary.query.filter_by(
        employee_id=current_user.employee_id
    ).order_by(Salary.payment_date.desc()).first()

    result = employee.to_dict()
    if latest_salary:
        result['latest_salary_amount'] = float(latest_salary.salary_amount) if latest_salary.salary_amount else 0
        result['latest_salary_category'] = latest_salary.salary_category
        result['payment_date'] = latest_salary.payment_date.isoformat() if latest_salary.payment_date else None
    else:
        result['latest_salary_amount'] = 0
        result['latest_salary_category'] = ''
        result['payment_date'] = None

    return layui_table_response([result])


@employee_view_bp.route('/clock-in', methods=['POST'])
@login_required_api
def start_work():
    """Employee clock in. Originally EmployeeViewServlet.startWork.

    Matches trigger set_late_type_trigger logic:
    - If clock in after 09:00 → late_type=1 (late)
    """
    if not current_user.employee_id:
        return layui_error_response('未关联员工信息')

    now = datetime.now()
    late_type = 1 if now.time() > time(9, 0, 0) else 0

    attendance = Attendance(
        employee_id=current_user.employee_id,
        log_time=now,
        log_type=0,
        late_type=late_type,
    )
    db.session.add(attendance)
    db.session.commit()
    return layui_success_response()


@employee_view_bp.route('/clock-out', methods=['POST'])
@login_required_api
def end_work():
    """Employee clock out. Originally EmployeeViewServlet.endWork.

    Matches trigger set_late_type_trigger logic:
    - If clock out before 18:00 → late_type=2 (early leave)
    """
    if not current_user.employee_id:
        return layui_error_response('未关联员工信息')

    now = datetime.now()
    late_type = 2 if now.time() < time(18, 0, 0) else 0

    attendance = Attendance(
        employee_id=current_user.employee_id,
        log_time=now,
        log_type=1,
        late_type=late_type,
    )
    db.session.add(attendance)
    db.session.commit()
    return layui_success_response()

from flask import Blueprint, request

from app.models.department import Department
from app.models.employee import Employee
from app.utils.response import layui_table_response, layui_error_response, layui_success_response
from app.utils.decorators import admin_required
from app.extensions import db

department_bp = Blueprint('department', __name__)


@department_bp.route('', methods=['GET', 'POST'])
@admin_required
def query_all_departments():
    """Query all departments. Originally DepartmentServlet.queryAllDepartments."""
    departments = Department.query.all()
    return layui_table_response([d.to_dict() for d in departments])


@department_bp.route('/add', methods=['POST'])
@admin_required
def add_department():
    """Add department. Originally DepartmentServlet.addDepartment."""
    data = request.form
    department = Department(
        department_id=data.get('department_id', type=int),
        department_name=data.get('department_name'),
        department_manager=data.get('department_manager'),
        employee_id=data.get('employee_id', type=int),
    )
    db.session.add(department)
    db.session.commit()
    return layui_success_response()


@department_bp.route('/delete', methods=['POST'])
@admin_required
def delete_department():
    """Delete department. Originally DepartmentServlet.deleteDepartment."""
    dept_id = request.form.get('department_id', type=int)
    department = Department.query.get(dept_id)
    if not department:
        return layui_error_response('部门不存在')
    db.session.delete(department)
    db.session.commit()
    return layui_success_response()


@department_bp.route('/update', methods=['POST'])
@admin_required
def update_department():
    """Update department. Originally DepartmentServlet.updateDepartment."""
    dept_id = request.form.get('department_id', type=int)
    department = Department.query.get(dept_id)
    if not department:
        return layui_error_response('部门不存在')

    data = request.form
    if data.get('department_name'):
        department.department_name = data['department_name']
    if data.get('department_manager'):
        department.department_manager = data['department_manager']
    if data.get('employee_id'):
        department.employee_id = int(data['employee_id'])

    db.session.commit()
    return layui_success_response()


@department_bp.route('/<int:dept_id>/employees', methods=['GET', 'POST'])
@admin_required
def query_department_all_emp(dept_id):
    """Query all employees in a department. Originally DepartmentServlet.queryDepartmentAllEmp."""
    department = Department.query.get(dept_id)
    if not department:
        return layui_error_response('部门不存在')
    employees = Employee.query.filter_by(department_id=dept_id).all()
    return layui_table_response([e.to_dict() for e in employees])

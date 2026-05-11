from flask import Blueprint, request
from sqlalchemy import or_

from app.models.employee import Employee
from app.models.department import Department
from app.models.job import Job
from app.utils.response import layui_table_response, layui_error_response, layui_success_response
from app.utils.decorators import admin_required
from app.extensions import db

employee_bp = Blueprint('employee', __name__)


@employee_bp.route('', methods=['GET', 'POST'])
@admin_required
def show_employees():
    """Show all employees. Originally EmployeeServlet.showEmployees."""
    employees = Employee.query.all()
    return layui_table_response([e.to_dict() for e in employees])


@employee_bp.route('/filter', methods=['GET', 'POST'])
@admin_required
def query_filter():
    """Filter employees by age/gender/qualification. Originally EmployeeServlet.queryFilter."""
    query = Employee.query

    gender = request.form.get('gender', type=int)
    age = request.form.get('age', type=int)
    qualification = request.form.get('qualification', type=int)

    if gender == 1:
        query = query.filter(Employee.gender == 'male')
    elif gender == 2:
        query = query.filter(Employee.gender == 'female')

    if age:
        if age == 10:  # 50+
            query = query.filter(Employee.age >= 50)
        elif age == 20:
            query = query.filter(Employee.age < 20)
        elif age == 30:
            query = query.filter(Employee.age < 30)
        elif age == 40:
            query = query.filter(Employee.age < 40)
        elif age == 50:
            query = query.filter(Employee.age < 50)

    if qualification:
        edu_map = {
            1: ['高中', '大专'],
            2: ['本科'],
            3: ['硕士'],
            4: ['博士'],
        }
        quals = edu_map.get(qualification, [])
        if quals:
            query = query.filter(Employee.qualification.in_(quals))

    employees = query.all()
    return layui_table_response([e.to_dict() for e in employees])


@employee_bp.route('/add', methods=['POST'])
@admin_required
def add_employee():
    """Add employee. Originally EmployeeServlet.addEmployee."""
    data = request.form
    employee = Employee(
        employee_id=data.get('employee_id', type=int),
        employee_name=data.get('employee_name'),
        gender=data.get('gender'),
        birthdate=data.get('birthdate'),
        age=data.get('age', type=int),
        phone_number=data.get('phone_number'),
        address=data.get('address'),
        email=data.get('email'),
        hire_date=data.get('hire_date'),
        qualification=data.get('qualification'),
        position_id=data.get('position_id', type=int),
        department_id=data.get('department_id', type=int),
    )
    db.session.add(employee)
    db.session.commit()
    return layui_success_response()


@employee_bp.route('/delete', methods=['POST'])
@admin_required
def delete_employee():
    """Delete employee. Originally EmployeeServlet.deleteEmployee."""
    employee_id = request.form.get('employee_id', type=int)
    employee = Employee.query.get(employee_id)
    if not employee:
        return layui_error_response('员工不存在')
    db.session.delete(employee)
    db.session.commit()
    return layui_success_response()


@employee_bp.route('/update', methods=['POST'])
@admin_required
def update_employee():
    """Update employee. Originally EmployeeServlet.updateEmployee."""
    employee_id = request.form.get('employee_id', type=int)
    employee = Employee.query.get(employee_id)
    if not employee:
        return layui_error_response('员工不存在')

    data = request.form
    if data.get('employee_name'):
        employee.employee_name = data['employee_name']
    if data.get('gender'):
        employee.gender = data['gender']
    if data.get('birthdate'):
        employee.birthdate = data['birthdate']
    if data.get('age'):
        employee.age = int(data['age'])
    if data.get('phone_number'):
        employee.phone_number = data['phone_number']
    if data.get('address'):
        employee.address = data['address']
    if data.get('email'):
        employee.email = data['email']
    if data.get('hire_date'):
        employee.hire_date = data['hire_date']
    if data.get('qualification'):
        employee.qualification = data['qualification']
    if data.get('position_id'):
        employee.position_id = int(data['position_id'])
    if data.get('department_id'):
        employee.department_id = int(data['department_id'])

    db.session.commit()
    return layui_success_response()

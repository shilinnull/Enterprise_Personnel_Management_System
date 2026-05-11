from flask import Blueprint, request

from app.models.salary import Salary
from app.utils.response import layui_table_response, layui_error_response, layui_success_response
from app.utils.decorators import admin_required
from app.extensions import db

salary_bp = Blueprint('salary', __name__)


@salary_bp.route('', methods=['GET', 'POST'])
@admin_required
def query_all_salary():
    """Query all salaries. Originally SalaryServlet.queryAllSalary."""
    salaries = Salary.query.all()
    return layui_table_response([s.to_dict() for s in salaries])


@salary_bp.route('/add', methods=['POST'])
@admin_required
def add_salary():
    """Add salary. Originally SalaryServlet.insertItem."""
    data = request.form
    salary = Salary(
        employee_id=data.get('employee_id', type=int),
        salary_amount=data.get('salary_amount', type=float),
        salary_category=data.get('salary_category'),
        payment_date=data.get('payment_date'),
    )
    db.session.add(salary)
    db.session.commit()
    return layui_success_response()


@salary_bp.route('/delete', methods=['POST'])
@admin_required
def delete_salary():
    """Delete salary. Originally SalaryServlet.deleteBySalaryEmployeeId."""
    salary_id = request.form.get('salary_id', type=int)
    salary = Salary.query.get(salary_id)
    if not salary:
        return layui_error_response('薪资记录不存在')
    db.session.delete(salary)
    db.session.commit()
    return layui_success_response()


@salary_bp.route('/update', methods=['POST'])
@admin_required
def update_salary():
    """Update salary. Originally SalaryServlet.updateItem."""
    salary_id = request.form.get('salary_id', type=int)
    salary = Salary.query.get(salary_id)
    if not salary:
        return layui_error_response('薪资记录不存在')

    data = request.form
    if data.get('employee_id'):
        salary.employee_id = int(data['employee_id'])
    if data.get('salary_amount'):
        salary.salary_amount = float(data['salary_amount'])
    if data.get('salary_category'):
        salary.salary_category = data['salary_category']
    if data.get('payment_date'):
        salary.payment_date = data['payment_date']

    db.session.commit()
    return layui_success_response()

from datetime import date

from flask import Blueprint, request

from app.models.employee_training import EmployeeTraining
from app.models.training import Training
from app.models.employee import Employee
from app.utils.response import layui_table_response, layui_error_response, layui_success_response
from app.utils.decorators import admin_required
from app.extensions import db

employee_training_bp = Blueprint('employee_training', __name__)


@employee_training_bp.route('/add', methods=['POST'])
@admin_required
def start_train():
    """Assign employee to training. Originally EmptrainingServlet.startTrain.

    Matches trigger logic:
    - trg_employee_training_insert_before: sets done_training=1 if end_date < CURDATE()
    - trg_employee_training_insert_after: increments training.total_participants
    """
    employee_id = request.form.get('employee_id', type=int)
    train_id = request.form.get('train_id')

    if not employee_id or not train_id:
        return layui_error_response('数据格式有误！')

    # Validate employee exists
    employee = Employee.query.get(employee_id)
    if not employee:
        return layui_error_response('员工不存在')

    # Validate training exists
    training = Training.query.get(train_id)
    if not training:
        return layui_error_response('培训项目不存在')

    # Check not already assigned
    existing = EmployeeTraining.query.filter_by(
        employee_id=employee_id, training_id=train_id
    ).first()
    if existing:
        return layui_error_response('该员工已参加此培训')

    # Calculate done_training based on end_date vs today
    done_training = 0
    if training.end_date and training.end_date < date.today():
        done_training = 1

    et = EmployeeTraining(
        employee_id=employee_id,
        training_id=train_id,
        done_training=done_training,
    )
    db.session.add(et)

    # Increment total_participants
    training.total_participants = (training.total_participants or 0) + 1

    db.session.commit()
    return layui_success_response()


@employee_training_bp.route('/<training_id>/employees', methods=['GET', 'POST'])
@admin_required
def query_train_emp_by_id(training_id):
    """Query employees in a training. Originally EmptrainingServlet.queryTrainEmpById."""
    records = EmployeeTraining.query.filter_by(training_id=training_id).all()
    result = []
    for r in records:
        emp = Employee.query.get(r.employee_id)
        if emp:
            result.append(emp.to_dict())
    return layui_table_response(result)

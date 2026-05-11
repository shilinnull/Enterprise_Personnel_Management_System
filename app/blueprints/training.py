from flask import Blueprint, request

from app.models.training import Training
from app.utils.response import layui_table_response, layui_error_response, layui_success_response
from app.utils.decorators import admin_required
from app.extensions import db

training_bp = Blueprint('training', __name__)


@training_bp.route('', methods=['GET', 'POST'])
@admin_required
def query_all_items():
    """Query all trainings. Originally TrainingServlet.queryAllItems."""
    trainings = Training.query.all()
    return layui_table_response([t.to_dict() for t in trainings])


@training_bp.route('/add', methods=['POST'])
@admin_required
def add_training():
    """Add training. Originally TrainingServlet.addTraining."""
    data = request.form
    training = Training(
        training_id=data.get('training_id'),
        training_name=data.get('training_name'),
        training_description=data.get('training_description'),
        start_date=data.get('start_date'),
        end_date=data.get('end_date'),
        total_participants=data.get('total_participants', type=int, default=0),
    )
    db.session.add(training)
    db.session.commit()
    return layui_success_response()


@training_bp.route('/delete', methods=['POST'])
@admin_required
def delete_item():
    """Delete training. Originally TrainingServlet.deleteItem."""
    training_id = request.form.get('training_id')
    training = Training.query.get(training_id)
    if not training:
        return layui_error_response('培训项目不存在')
    db.session.delete(training)
    db.session.commit()
    return layui_success_response()


@training_bp.route('/update', methods=['POST'])
@admin_required
def update_training():
    """Update training. Originally TrainingServlet.updateTraining."""
    training_id = request.form.get('training_id')
    training = Training.query.get(training_id)
    if not training:
        return layui_error_response('培训项目不存在')

    data = request.form
    if data.get('training_name'):
        training.training_name = data['training_name']
    if data.get('training_description'):
        training.training_description = data['training_description']
    if data.get('start_date'):
        training.start_date = data['start_date']
    if data.get('end_date'):
        training.end_date = data['end_date']
    if data.get('total_participants'):
        training.total_participants = int(data['total_participants'])

    db.session.commit()
    return layui_success_response()

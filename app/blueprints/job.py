from flask import Blueprint, request

from app.models.job import Job
from app.utils.response import layui_table_response, layui_error_response, layui_success_response
from app.utils.decorators import admin_required
from app.extensions import db

job_bp = Blueprint('job', __name__)


@job_bp.route('', methods=['GET', 'POST'])
@admin_required
def query_all_job():
    """Query all jobs. Originally JobServlet.queryAllJob."""
    jobs = Job.query.all()
    return layui_table_response([j.to_dict() for j in jobs])


@job_bp.route('/add', methods=['POST'])
@admin_required
def add_job():
    """Add job. Originally JobServlet.addJob."""
    data = request.form
    job = Job(
        position_id=data.get('position_id', type=int),
        position_name=data.get('position_name'),
        responsibilities=data.get('responsibilities'),
    )
    db.session.add(job)
    db.session.commit()
    return layui_success_response()


@job_bp.route('/delete', methods=['POST'])
@admin_required
def delete_job():
    """Delete job. Originally JobServlet.deleteJobById."""
    job_id = request.form.get('position_id', type=int)
    job = Job.query.get(job_id)
    if not job:
        return layui_error_response('岗位不存在')
    db.session.delete(job)
    db.session.commit()
    return layui_success_response()


@job_bp.route('/update', methods=['POST'])
@admin_required
def update_job():
    """Update job. Originally JobServlet.updateJob."""
    job_id = request.form.get('position_id', type=int)
    job = Job.query.get(job_id)
    if not job:
        return layui_error_response('岗位不存在')

    data = request.form
    if data.get('position_name'):
        job.position_name = data['position_name']
    if data.get('responsibilities'):
        job.responsibilities = data['responsibilities']

    db.session.commit()
    return layui_success_response()

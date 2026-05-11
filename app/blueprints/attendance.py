from datetime import datetime, time
from collections import defaultdict

from flask import Blueprint, request

from app.models.attendance import Attendance
from app.models.employee import Employee
from app.utils.response import layui_table_response, layui_error_response, layui_success_response
from app.utils.decorators import admin_required
from app.extensions import db

attendance_bp = Blueprint('attendance', __name__)


@attendance_bp.route('', methods=['GET', 'POST'])
@admin_required
def query_all_log():
    """Query all attendance logs with late_type calculation.

    Originally AttendanceServlet.queryAllLog.
    Late type calculation matches AttendanceServiceImpl.queryAllLogAddLateType():
    - log_type=0 (clock in) after 09:00 → late_type=1 (late)
    - log_type=1 (clock out) before 18:00 → late_type=2 (early leave)
    - Otherwise → late_type=0 (normal)
    """
    attendances = Attendance.query.all()
    result = []
    for att in attendances:
        late_type = 0
        if att.log_time and att.log_type is not None:
            log_t = att.log_time.time()
            if att.log_type == 0 and log_t > time(9, 0, 0):
                late_type = 1
            elif att.log_type == 1 and log_t < time(18, 0, 0):
                late_type = 2

        result.append({
            'attendance_id': att.attendance_id,
            'employee_id': att.employee_id,
            'log_time': att.log_time.strftime('%Y-%m-%d %H:%M:%S') if att.log_time else None,
            'log_type': att.log_type,
            'late_type': late_type,
        })
    return layui_table_response(result)


@attendance_bp.route('/delete', methods=['POST'])
@admin_required
def delete_log_by_id():
    """Delete attendance log. Originally AttendanceServlet.deleteLogById."""
    att_id = request.form.get('attendance_id', type=int)
    att = Attendance.query.get(att_id)
    if not att:
        return layui_error_response('记录不存在')
    db.session.delete(att)
    db.session.commit()
    return layui_success_response()


@attendance_bp.route('/old', methods=['POST'])
@admin_required
def delete_by_week():
    """Delete attendance records older than 1 week from latest.

    Originally AttendanceServlet.deleteByWeek.
    Deletes records where log_time < (latest log_time - 7 days).
    """
    latest = Attendance.query.order_by(Attendance.log_time.desc()).first()
    if not latest or not latest.log_time:
        return layui_success_response()

    from datetime import timedelta
    cutoff = latest.log_time - timedelta(days=7)
    Attendance.query.filter(Attendance.log_time < cutoff).delete()
    db.session.commit()
    return layui_success_response()


@attendance_bp.route('/weekly-stats', methods=['GET', 'POST'])
@admin_required
def query_latest_week_log():
    """Get attendance logs grouped by day for the last 7 days.

    Originally AttendanceServlet.queryLatestWeekLog.
    Returns data for ECharts rendering filled with empty days if no records.
    """
    from datetime import timedelta, date

    latest = Attendance.query.order_by(Attendance.log_time.desc()).first()
    if not latest or not latest.log_time:
        return layui_table_response([])

    end_date = latest.log_time.date()
    start_date = end_date - timedelta(days=6)

    attendances = Attendance.query.filter(
        Attendance.log_time >= start_date,
        Attendance.log_time <= end_date + timedelta(days=1)
    ).all()

    # Group by date
    daily_groups = defaultdict(lambda: {'clock_in': 0, 'clock_out': 0})
    for att in attendances:
        day_key = att.log_time.strftime('%Y-%m-%d')
        if att.log_type == 0:
            daily_groups[day_key]['clock_in'] += 1
        elif att.log_type == 1:
            daily_groups[day_key]['clock_out'] += 1

    # Fill in all 7 days
    result = []
    for i in range(7):
        day = end_date - timedelta(days=6 - i)
        day_key = day.strftime('%Y-%m-%d')
        result.append({
            'date': day_key,
            'clock_in': daily_groups[day_key]['clock_in'],
            'clock_out': daily_groups[day_key]['clock_out'],
        })

    return layui_table_response(result)


@attendance_bp.route('/log-type-count', methods=['GET', 'POST'])
@admin_required
def get_log_type_number():
    """Get count of logs by type. Originally AttendanceServlet.getLogTypeNumber."""
    total = Attendance.query.count()
    clock_in = Attendance.query.filter_by(log_type=0).count()
    clock_out = Attendance.query.filter_by(log_type=1).count()

    return layui_table_response([{
        'total': total,
        'clock_in': clock_in,
        'clock_out': clock_out,
    }])

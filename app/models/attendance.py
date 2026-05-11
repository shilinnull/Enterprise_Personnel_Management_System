from app.extensions import db


class Attendance(db.Model):
    __tablename__ = 'attendance'

    attendance_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    employee_id = db.Column(db.Integer, db.ForeignKey('employee.employee_id', ondelete='CASCADE'),
                            primary_key=True)
    log_time = db.Column(db.DateTime)
    log_type = db.Column(db.Integer)
    late_type = db.Column(db.Integer)

    # relationships
    employee = db.relationship('Employee', back_populates='attendances')

    def to_dict(self):
        return {
            'attendance_id': self.attendance_id,
            'employee_id': self.employee_id,
            'log_time': self.log_time.strftime('%Y-%m-%d %H:%M:%S') if self.log_time else None,
            'log_type': self.log_type,
            'late_type': self.late_type,
        }

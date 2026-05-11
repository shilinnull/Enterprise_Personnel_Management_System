from app.extensions import db


class Department(db.Model):
    __tablename__ = 'department'

    department_id = db.Column(db.Integer, primary_key=True)
    department_name = db.Column(db.String(50))
    department_manager = db.Column(db.String(50))
    employee_id = db.Column(db.Integer, db.ForeignKey('employee.employee_id', ondelete='SET NULL'), nullable=True)

    # relationships
    manager = db.relationship('Employee', foreign_keys=[employee_id])
    employees = db.relationship('Employee', back_populates='department',
                                foreign_keys='Employee.department_id')

    def to_dict(self):
        return {
            'department_id': self.department_id,
            'department_name': self.department_name,
            'department_manager': self.department_manager,
            'employee_id': self.employee_id,
        }

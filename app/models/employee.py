from app.extensions import db


class Employee(db.Model):
    __tablename__ = 'employee'

    employee_id = db.Column(db.Integer, primary_key=True)
    employee_name = db.Column(db.String(50), nullable=False)
    gender = db.Column(db.Enum('male', 'female'), nullable=False)
    birthdate = db.Column(db.Date, nullable=False)
    age = db.Column(db.Integer)
    phone_number = db.Column(db.String(20))
    address = db.Column(db.String(100))
    email = db.Column(db.String(50))
    hire_date = db.Column(db.Date)
    qualification = db.Column(db.String(50))
    position_id = db.Column(db.Integer, db.ForeignKey('job.position_id'))
    department_id = db.Column(db.Integer, db.ForeignKey('department.department_id'))

    # relationships
    department = db.relationship('Department', back_populates='employees', foreign_keys=[department_id])
    job = db.relationship('Job', back_populates='employees')
    user = db.relationship('User', back_populates='employee', uselist=False)
    attendances = db.relationship('Attendance', back_populates='employee', lazy='dynamic')
    salaries = db.relationship('Salary', back_populates='employee', lazy='dynamic')
    trainings = db.relationship('EmployeeTraining', back_populates='employee')

    def to_dict(self):
        return {
            'employee_id': self.employee_id,
            'employee_name': self.employee_name,
            'gender': self.gender,
            'birthdate': self.birthdate.isoformat() if self.birthdate else None,
            'age': self.age,
            'phone_number': self.phone_number,
            'address': self.address,
            'email': self.email,
            'hire_date': self.hire_date.isoformat() if self.hire_date else None,
            'qualification': self.qualification,
            'position_id': self.position_id,
            'department_id': self.department_id,
        }

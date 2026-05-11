from app.extensions import db


class Salary(db.Model):
    __tablename__ = 'salary'

    salary_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    employee_id = db.Column(db.Integer, db.ForeignKey('employee.employee_id', ondelete='CASCADE'))
    salary_amount = db.Column(db.Numeric(10, 2))
    salary_category = db.Column(db.String(50))
    payment_date = db.Column(db.Date)

    # relationships
    employee = db.relationship('Employee', back_populates='salaries')

    def to_dict(self):
        return {
            'salary_id': self.salary_id,
            'employee_id': self.employee_id,
            'salary_amount': float(self.salary_amount) if self.salary_amount else None,
            'salary_category': self.salary_category,
            'payment_date': self.payment_date.isoformat() if self.payment_date else None,
        }

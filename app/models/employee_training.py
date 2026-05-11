from app.extensions import db


class EmployeeTraining(db.Model):
    __tablename__ = 'employee_training'

    employee_id = db.Column(db.Integer, db.ForeignKey('employee.employee_id', ondelete='CASCADE'),
                            primary_key=True)
    training_id = db.Column(db.String(8), db.ForeignKey('training.training_id', ondelete='CASCADE'),
                            primary_key=True)
    done_training = db.Column(db.Integer, default=0)

    # relationships
    employee = db.relationship('Employee', back_populates='trainings')
    training = db.relationship('Training', back_populates='employees')

    def to_dict(self):
        return {
            'employee_id': self.employee_id,
            'training_id': self.training_id,
            'done_training': self.done_training,
        }

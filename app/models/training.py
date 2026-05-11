from app.extensions import db


class Training(db.Model):
    __tablename__ = 'training'

    training_id = db.Column(db.String(8), primary_key=True)
    training_name = db.Column(db.String(100))
    training_description = db.Column(db.String(512))
    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)
    total_participants = db.Column(db.Integer, default=0)

    # relationships
    employees = db.relationship('EmployeeTraining', back_populates='training')

    def to_dict(self):
        return {
            'training_id': self.training_id,
            'training_name': self.training_name,
            'training_description': self.training_description,
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'total_participants': self.total_participants,
        }

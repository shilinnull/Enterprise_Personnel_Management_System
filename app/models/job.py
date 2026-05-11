from app.extensions import db


class Job(db.Model):
    __tablename__ = 'job'

    position_id = db.Column(db.Integer, primary_key=True)
    position_name = db.Column(db.String(50))
    responsibilities = db.Column(db.String(512))

    # relationships
    employees = db.relationship('Employee', back_populates='job')

    def to_dict(self):
        return {
            'position_id': self.position_id,
            'position_name': self.position_name,
            'responsibilities': self.responsibilities,
        }

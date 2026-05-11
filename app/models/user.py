from app.extensions import db
from flask_login import UserMixin


class User(UserMixin, db.Model):
    __tablename__ = 'user_info'

    user_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    user_password = db.Column(db.String(255), nullable=False)
    login_time = db.Column(db.DateTime)
    permission_level = db.Column(db.Integer)
    employee_id = db.Column(db.Integer, db.ForeignKey('employee.employee_id'))

    # relationship
    employee = db.relationship('Employee', back_populates='user')

    def get_id(self):
        return str(self.user_id)

    def to_dict(self):
        return {
            'user_id': self.user_id,
            'username': self.username,
            'login_time': self.login_time.strftime('%Y-%m-%d %H:%M:%S') if self.login_time else None,
            'permission_level': self.permission_level,
            'employee_id': self.employee_id,
        }

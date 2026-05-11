from flask import Flask
from config import Config
from app.extensions import db, login_manager


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)

    # Set up user_loader for Flask-Login
    from app.models.user import User

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # Register blueprints
    from app.blueprints.auth import auth_bp
    from app.blueprints.employee import employee_bp
    from app.blueprints.department import department_bp
    from app.blueprints.job import job_bp
    from app.blueprints.attendance import attendance_bp
    from app.blueprints.salary import salary_bp
    from app.blueprints.training import training_bp
    from app.blueprints.employee_training import employee_training_bp
    from app.blueprints.employee_view import employee_view_bp

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(employee_bp, url_prefix='/api/employees')
    app.register_blueprint(department_bp, url_prefix='/api/departments')
    app.register_blueprint(job_bp, url_prefix='/api/jobs')
    app.register_blueprint(attendance_bp, url_prefix='/api/attendances')
    app.register_blueprint(salary_bp, url_prefix='/api/salaries')
    app.register_blueprint(training_bp, url_prefix='/api/trainings')
    app.register_blueprint(employee_training_bp, url_prefix='/api/employee-trainings')
    app.register_blueprint(employee_view_bp, url_prefix='/api/employee-portal')

    # View routes
    @app.route('/')
    def index():
        from flask import redirect, url_for
        return redirect(url_for('auth.login'))

    @app.route('/manage')
    def manage_index():
        from flask import render_template
        return render_template('manage/manage_index.html')

    @app.route('/employee')
    def employee_index():
        from flask import render_template
        return render_template('employee/index.html')

    return app

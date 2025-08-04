from flask import Blueprint, render_template, abort
from flask_login import login_required, current_user

routes_bp = Blueprint('routes', __name__)

@routes_bp.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html', username=current_user.username, role=current_user.role)

def role_required(role):
    from functools import wraps
    from flask import redirect, url_for, flash

    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if current_user.role != role:
                abort(403)
            return f(*args, **kwargs)
        return decorated_function
    return decorator

@routes_bp.route('/admin')
@login_required
@role_required('admin')
def admin():
    return render_template('admin.html', username=current_user.username)

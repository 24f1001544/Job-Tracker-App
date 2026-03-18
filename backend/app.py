import os
from flask import Flask
from flask_restful import Api
from flask_cors import CORS
from flask_security import Security, SQLAlchemyUserDatastore
from database import db
from models import User, Role
from api import JobApplicationListAPI, JobApplicationAPI
from auth import auth_bp

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}}, supports_credentials=True, allow_headers='*')

basedir = os.path.abspath(os.path.dirname(__name__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'job_tracker.sqlite3')
app.config['SECRET_KEY'] = 'super-secret-key-change-me'
app.config['SECURITY_PASSWORD_SALT'] = 'salt-change-me'
app.config['SECURITY_PASSWORD_HASH'] = 'pbkdf2_sha512'
app.config['SECURITY_TOKEN_AUTHENTICATION_HEADER'] = 'Authentication-Token'
app.config['WTF_CSRF_ENABLED'] = False # Disable CSRF for API

db.init_app(app)

user_datastore = SQLAlchemyUserDatastore(db, User, Role)
security = Security(app, user_datastore)

api = Api(app)
api.add_resource(JobApplicationListAPI, '/api/applications')
api.add_resource(JobApplicationAPI, '/api/applications/<int:app_id>')

app.register_blueprint(auth_bp, url_prefix='/api/auth')

with app.app_context():
    db.create_all()
    # Create required roles if they don't exist
    if not user_datastore.find_role('admin'):
        user_datastore.create_role(name='admin', description='Administrator')
    if not user_datastore.find_role('user'):
        user_datastore.create_role(name='user', description='Regular User')
    db.session.commit()

if __name__ == '__main__':
    app.run(debug=True, port=5000)

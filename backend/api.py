from flask import request, jsonify
from flask_restful import Resource, reqparse
from flask_security import auth_required, current_user
from models import JobApplication
from database import db

# Parser for creating/updating applications
application_parser = reqparse.RequestParser()
application_parser.add_argument('company', type=str, required=True, help='Company name is required')
application_parser.add_argument('role', type=str, required=True, help='Role is required')
application_parser.add_argument('status', type=str, default='Applied')
application_parser.add_argument('notes', type=str, default='')

class JobApplicationListAPI(Resource):
    @auth_required('token')
    def get(self):
        apps = JobApplication.query.filter_by(user_id=current_user.id).all()
        result = []
        for app in apps:
            result.append({
                'id': app.id,
                'company': app.company,
                'role': app.role,
                'status': app.status,
                'date': app.application_date.isoformat() if app.application_date else None,
                'notes': app.notes
            })
        return jsonify(result)

    @auth_required('token')
    def post(self):
        args = application_parser.parse_args()
        new_app = JobApplication(
            user_id=current_user.id,
            company=args['company'],
            role=args['role'],
            status=args['status'],
            notes=args['notes']
        )
        db.session.add(new_app)
        db.session.commit()
        return {'message': 'Application created successfully', 'id': new_app.id}, 201

class JobApplicationAPI(Resource):
    @auth_required('token')
    def get(self, app_id):
        app = JobApplication.query.filter_by(id=app_id, user_id=current_user.id).first()
        if not app:
            return {'message': 'Application not found'}, 404
        return {
            'id': app.id,
            'company': app.company,
            'role': app.role,
            'status': app.status,
            'date': app.application_date.isoformat() if app.application_date else None,
            'notes': app.notes
        }

    @auth_required('token')
    def put(self, app_id):
        app = JobApplication.query.filter_by(id=app_id, user_id=current_user.id).first()
        if not app:
            return {'message': 'Application not found'}, 404
            
        args = application_parser.parse_args()
        app.company = args['company']
        app.role = args['role']
        app.status = args['status']
        app.notes = args['notes']
        
        db.session.commit()
        return {'message': 'Application updated successfully'}

    @auth_required('token')
    def delete(self, app_id):
        app = JobApplication.query.filter_by(id=app_id, user_id=current_user.id).first()
        if not app:
            return {'message': 'Application not found'}, 404
            
        db.session.delete(app)
        db.session.commit()
        return {'message': 'Application deleted successfully'}

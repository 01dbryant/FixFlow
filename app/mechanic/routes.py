from flask import request, jsonify
from app import db
from app.mechanic import mechanic_bp
from app.models import Mechanic
from app.mechanic.schemas import mechanic_schema, mechanics_schema


@mechanic_bp.route('/', methods=['POST'])
def create_mechanic():
    """Create a new Mechanic"""
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data.get('name') or not data.get('email'):
            return jsonify({'error': 'Name and email are required'}), 400
        
        # Check if email already exists
        existing_mechanic = Mechanic.query.filter_by(email=data['email']).first()
        if existing_mechanic:
            return jsonify({'error': 'Email already exists'}), 400
        
        # Create new mechanic
        new_mechanic = mechanic_schema.load(data, session=db.session)
        db.session.add(new_mechanic)
        db.session.commit()
        
        return jsonify(mechanic_schema.dump(new_mechanic)), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400


@mechanic_bp.route('/', methods=['GET'])
def get_all_mechanics():
    """Retrieve all Mechanics"""
    try:
        mechanics = Mechanic.query.all()
        return jsonify(mechanics_schema.dump(mechanics)), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@mechanic_bp.route('/<int:id>', methods=['GET'])
def get_mechanic(id):
    """Retrieve a specific Mechanic by ID"""
    try:
        mechanic = Mechanic.query.get(id)
        
        if not mechanic:
            return jsonify({'error': 'Mechanic not found'}), 404
        
        return jsonify(mechanic_schema.dump(mechanic)), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@mechanic_bp.route('/<int:id>', methods=['PUT'])
def update_mechanic(id):
    """Update a specific Mechanic based on the id"""
    try:
        mechanic = Mechanic.query.get(id)
        
        if not mechanic:
            return jsonify({'error': 'Mechanic not found'}), 404
        
        data = request.get_json()
        
        # Check if updating email and if it already exists for another mechanic
        if 'email' in data and data['email'] != mechanic.email:
            existing_mechanic = Mechanic.query.filter_by(email=data['email']).first()
            if existing_mechanic:
                return jsonify({'error': 'Email already exists'}), 400
        
        # Update fields
        if 'name' in data:
            mechanic.name = data['name']
        if 'email' in data:
            mechanic.email = data['email']
        if 'phone' in data:
            mechanic.phone = data['phone']
        if 'specialty' in data:
            mechanic.specialty = data['specialty']
        
        db.session.commit()
        
        return jsonify(mechanic_schema.dump(mechanic)), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400


@mechanic_bp.route('/<int:id>', methods=['DELETE'])
def delete_mechanic(id):
    """Delete a specific Mechanic based on the id"""
    try:
        mechanic = Mechanic.query.get(id)
        
        if not mechanic:
            return jsonify({'error': 'Mechanic not found'}), 404
        
        db.session.delete(mechanic)
        db.session.commit()
        
        return jsonify({'message': f'Mechanic {mechanic.name} deleted successfully'}), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

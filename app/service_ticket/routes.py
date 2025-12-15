from flask import request, jsonify
from app import db
from app.service_ticket import service_ticket_bp
from app.models import ServiceTicket, Mechanic
from app.service_ticket.schemas import service_ticket_schema, service_tickets_schema


@service_ticket_bp.route('/', methods=['POST'])
def create_service_ticket():
    """Create a new Service Ticket"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['title', 'description', 'customer_name']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'error': f'{field} is required'}), 400
        
        # Create new service ticket
        new_ticket = service_ticket_schema.load(data, session=db.session)
        db.session.add(new_ticket)
        db.session.commit()
        
        return jsonify(service_ticket_schema.dump(new_ticket)), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400


@service_ticket_bp.route('/', methods=['GET'])
def get_all_service_tickets():
    """Retrieve all Service Tickets"""
    try:
        tickets = ServiceTicket.query.all()
        return jsonify(service_tickets_schema.dump(tickets)), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@service_ticket_bp.route('/<int:ticket_id>', methods=['GET'])
def get_service_ticket(ticket_id):
    """Retrieve a specific Service Ticket by ID"""
    try:
        ticket = ServiceTicket.query.get(ticket_id)
        
        if not ticket:
            return jsonify({'error': 'Service ticket not found'}), 404
        
        return jsonify(service_ticket_schema.dump(ticket)), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@service_ticket_bp.route('/<int:ticket_id>/assign-mechanic/<int:mechanic_id>', methods=['PUT'])
def assign_mechanic(ticket_id, mechanic_id):
    """Assign a mechanic to a service ticket"""
    try:
        ticket = ServiceTicket.query.get(ticket_id)
        mechanic = Mechanic.query.get(mechanic_id)
        
        if not ticket:
            return jsonify({'error': 'Service ticket not found'}), 404
        
        if not mechanic:
            return jsonify({'error': 'Mechanic not found'}), 404
        
        # Check if mechanic is already assigned
        if mechanic in ticket.mechanics:
            return jsonify({'message': 'Mechanic already assigned to this ticket'}), 200
        
        # Add mechanic to ticket
        ticket.mechanics.append(mechanic)
        db.session.commit()
        
        return jsonify({
            'message': f'Mechanic {mechanic.name} assigned to ticket {ticket.title}',
            'ticket': service_ticket_schema.dump(ticket)
        }), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400


@service_ticket_bp.route('/<int:ticket_id>/remove-mechanic/<int:mechanic_id>', methods=['PUT'])
def remove_mechanic(ticket_id, mechanic_id):
    """Remove a mechanic from a service ticket"""
    try:
        ticket = ServiceTicket.query.get(ticket_id)
        mechanic = Mechanic.query.get(mechanic_id)
        
        if not ticket:
            return jsonify({'error': 'Service ticket not found'}), 404
        
        if not mechanic:
            return jsonify({'error': 'Mechanic not found'}), 404
        
        # Check if mechanic is assigned
        if mechanic not in ticket.mechanics:
            return jsonify({'error': 'Mechanic is not assigned to this ticket'}), 400
        
        # Remove mechanic from ticket
        ticket.mechanics.remove(mechanic)
        db.session.commit()
        
        return jsonify({
            'message': f'Mechanic {mechanic.name} removed from ticket {ticket.title}',
            'ticket': service_ticket_schema.dump(ticket)
        }), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400


@service_ticket_bp.route('/<int:ticket_id>', methods=['PUT'])
def update_service_ticket(ticket_id):
    """Update a service ticket"""
    try:
        ticket = ServiceTicket.query.get(ticket_id)
        
        if not ticket:
            return jsonify({'error': 'Service ticket not found'}), 404
        
        data = request.get_json()
        
        # Update fields
        if 'title' in data:
            ticket.title = data['title']
        if 'description' in data:
            ticket.description = data['description']
        if 'customer_name' in data:
            ticket.customer_name = data['customer_name']
        if 'customer_email' in data:
            ticket.customer_email = data['customer_email']
        if 'status' in data:
            ticket.status = data['status']
        if 'priority' in data:
            ticket.priority = data['priority']
        
        db.session.commit()
        
        return jsonify(service_ticket_schema.dump(ticket)), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

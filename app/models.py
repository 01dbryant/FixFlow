from app import db
from datetime import datetime

# Association table for many-to-many relationship
service_ticket_mechanics = db.Table('service_ticket_mechanics',
    db.Column('service_ticket_id', db.Integer, db.ForeignKey('service_ticket.id'), primary_key=True),
    db.Column('mechanic_id', db.Integer, db.ForeignKey('mechanic.id'), primary_key=True)
)


class Mechanic(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(20))
    specialty = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship to service tickets
    service_tickets = db.relationship('ServiceTicket', secondary=service_ticket_mechanics, 
                                     back_populates='mechanics')
    
    def __repr__(self):
        return f'<Mechanic {self.name}>'


class ServiceTicket(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    customer_name = db.Column(db.String(100), nullable=False)
    customer_email = db.Column(db.String(120))
    status = db.Column(db.String(50), default='open')  # open, in_progress, completed
    priority = db.Column(db.String(20), default='medium')  # low, medium, high
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationship to mechanics
    mechanics = db.relationship('Mechanic', secondary=service_ticket_mechanics, 
                               back_populates='service_tickets')
    
    def __repr__(self):
        return f'<ServiceTicket {self.title}>'

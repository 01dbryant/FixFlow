from flask import Blueprint

service_ticket_bp = Blueprint('service_ticket', __name__)

# Import routes after blueprint initialization
from app.service_ticket import routes

from flask import Blueprint

mechanic_bp = Blueprint('mechanic', __name__)

# Import routes after blueprint initialization
from app.mechanic import routes

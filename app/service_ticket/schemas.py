from app import ma
from app.models import ServiceTicket
from app.mechanic.schemas import MechanicSchema


class ServiceTicketSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = ServiceTicket
        load_instance = True
        include_fk = True
        include_relationships = True
    
    # Nested mechanic information
    mechanics = ma.Nested(MechanicSchema, many=True, exclude=('service_tickets',))


# Create schema instances
service_ticket_schema = ServiceTicketSchema()
service_tickets_schema = ServiceTicketSchema(many=True)

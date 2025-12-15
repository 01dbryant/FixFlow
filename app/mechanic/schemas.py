from app import ma
from app.models import Mechanic


class MechanicSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Mechanic
        load_instance = True
        include_fk = True
        exclude = ('service_tickets',)


# Create schema instances
mechanic_schema = MechanicSchema()
mechanics_schema = MechanicSchema(many=True)

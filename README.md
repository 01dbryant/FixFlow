# FixFlow - Mechanic and Service Ticket Management API

A Flask REST API for managing mechanics and service tickets with many-to-many relationships.

## Project Structure

```
FixFlow/
├── app/
│   ├── __init__.py           # Flask app initialization and blueprint registration
│   ├── models.py             # SQLAlchemy models (Mechanic, ServiceTicket)
│   ├── mechanic/
│   │   ├── __init__.py       # Mechanic blueprint initialization
│   │   ├── routes.py         # Mechanic CRUD routes
│   │   └── schemas.py        # Mechanic Marshmallow schemas
│   └── service_ticket/
│       ├── __init__.py       # Service Ticket blueprint initialization
│       ├── routes.py         # Service Ticket routes
│       └── schemas.py        # Service Ticket Marshmallow schemas
├── run.py                    # Application entry point
├── requirements.txt          # Python dependencies
└── FixFlow_API_Collection.postman_collection.json  # Postman tests
```

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python run.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Mechanics (`/mechanics`)

- **POST /** - Create a new mechanic
- **GET /** - Retrieve all mechanics
- **GET /<int:id>** - Retrieve a specific mechanic
- **PUT /<int:id>** - Update a specific mechanic
- **DELETE /<int:id>** - Delete a specific mechanic

### Service Tickets (`/service-tickets`)

- **POST /** - Create a new service ticket
- **GET /** - Retrieve all service tickets
- **GET /<int:ticket_id>** - Retrieve a specific service ticket
- **PUT /<int:ticket_id>** - Update a service ticket
- **PUT /<int:ticket_id>/assign-mechanic/<int:mechanic_id>** - Assign a mechanic to a ticket
- **PUT /<int:ticket_id>/remove-mechanic/<int:mechanic_id>** - Remove a mechanic from a ticket

## Testing with Postman

Import the `FixFlow_API_Collection.postman_collection.json` file into Postman to test all endpoints.

### Example Testing Flow:

1. Create a mechanic (POST /mechanics/)
2. Create a service ticket (POST /service-tickets/)
3. Assign the mechanic to the ticket (PUT /service-tickets/1/assign-mechanic/1)
4. Retrieve all tickets to see the relationship (GET /service-tickets/)
5. Remove the mechanic from the ticket (PUT /service-tickets/1/remove-mechanic/1)

## Models

### Mechanic
- id (Integer, Primary Key)
- name (String, Required)
- email (String, Required, Unique)
- phone (String)
- specialty (String)
- created_at (DateTime)
- service_tickets (Relationship)

### ServiceTicket
- id (Integer, Primary Key)
- title (String, Required)
- description (Text, Required)
- customer_name (String, Required)
- customer_email (String)
- status (String: open, in_progress, completed)
- priority (String: low, medium, high)
- created_at (DateTime)
- updated_at (DateTime)
- mechanics (Relationship)

## Features

- ✅ Full CRUD operations for Mechanics
- ✅ Service Ticket management
- ✅ Many-to-many relationship between Mechanics and Service Tickets
- ✅ SQLAlchemy ORM with SQLite database
- ✅ Marshmallow serialization/deserialization
- ✅ Blueprint-based modular architecture
- ✅ Postman collection for API testing

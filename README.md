# Pizza Ordering API
A RESTful Pizza Ordering API built using FastAPI and PostgreSQL.

## Tech Stack
- Python
- FastAPI
- PostgreSQL
- SQLAlchemy ORM
- Pydantic
- JWT Authentication
- Werkzeug Password Hashing

## Features

### Authentication
- User registration
- User login
- Password hashing
- JWT access and refresh tokens
- Protected endpoints

### User Features
- Place a pizza order
- View personal orders
- Update an order
- Delete an order

### Admin Features
- Update order status
- Manage order progress

## Installation

1. Clone the repository:
   `git clone YOUR_REPOSITORY_URL`

2. Create a virtual environment:
   `python -m venv venv`

3. Activate it:
   `venv\Scripts\activate`

4. Install dependencies:
   `pip install -r requirements.txt`

5. Create a `.env` file and configure your database URL and JWT secret.

6. Run the application:
   `uvicorn main:app --reload`

7. Open the API documentation:
   `http://127.0.0.1:8000/docs`

## Author
Your Name

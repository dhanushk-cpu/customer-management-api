Customer Management API

Project Overview

A RESTful Customer Management API built using Python, FastAPI, PostgreSQL, SQLAlchemy, and Alembic.

This project provides APIs to create, retrieve, update, and delete customer information with API key authentication.

Technologies Used

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Pydantic
- Git & GitHub

Project Structure

customer_management_api/
├── alembic/
├── src/
│   └── customer_management_api/
│       ├── database.py
│       ├── dependencies.py
│       ├── main.py
│       ├── models.py
│       ├── routes.py
│       ├── schemas.py
│       └── security.py
├── tests/
├── .env.example
├── .gitignore
├── alembic.ini
├── pyproject.toml
└── README.md

Features

- Create a customer
- Get all customers
- Get customer by ID
- Update customer details
- Delete a customer
- API key authentication
- PostgreSQL database integration
- Database migrations using Alembic

API Endpoints

Method| Endpoint| Description
POST| /customers/| Create customer
GET| /customers/| Get all customers
GET| /customers/{customer_id}| Get customer
PUT| /customers/{customer_id}| Update customer
DELETE| /customers/{customer_id}| Delete customer
GET| /health| Health check

Installation

1. Clone the repository.
2. Create a Python virtual environment.
3. Install project dependencies.
4. Configure your ".env" file using ".env.example".
5. Run database migrations.
6. Start the FastAPI server.

Run the Application

uvicorn customer_management_api.main:app --reload

Open Swagger documentation:

http://127.0.0.1:8000/docs

Environment Variables

Configure the following variables in your local ".env" file:

- DATABASE_URL
- API_KEY

Never upload your actual ".env" file or credentials to GitHub.

Author

Customer Management API Project

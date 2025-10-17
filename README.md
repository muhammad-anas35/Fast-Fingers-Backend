# FastAPI User Authentication API

A professional FastAPI implementation for user sign-up and sign-in functionality with secure JWT token authentication.

## Features

- User registration with name, email, and password
- Secure login with email and password
- JWT token-based authentication
- Password hashing using bcrypt
- Duplicate email prevention
- Comprehensive error handling

## Endpoints

### `POST /sign_up`
Register a new user account.

**Request body:**
```json
{
  "name": "string",
  "email": "string",
  "password": "string"
}
```

**Response:**
```json
{
  "access_token": "string",
  "token_type": "bearer"
}
```

### `POST /sign_in`
Authenticate an existing user.

**Form data:**
```
username: email address
password: password
```

**Response:**
```json
{
  "access_token": "string",
  "token_type": "bearer"
}
```

## Security

- Passwords are securely hashed using bcrypt
- Authentication tokens are JWTs with configurable expiration
- Input validation to prevent common security vulnerabilities

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
uvicorn main:app --reload
```

## Testing

Run the test suite:
```bash
python -m pytest
```

## Project Structure

- `main.py` - Contains the FastAPI application and endpoints
- `models.py` - Pydantic models for request/response validation
- `security.py` - Security utilities including password hashing and token creation
- `database.py` - Database implementation (in-memory for this example)
- `tests.py` - Test suite for API endpoints

## Requirements

- Python 3.7+
- FastAPI
- uvicorn
- python-jose[cryptography]
- passlib[bcrypt]

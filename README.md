# FastAPI User Authentication API

A professional FastAPI implementation for user sign-up and sign-in functionality with secure JWT token authentication.

## Features

- User registration with full name, email, and password
- Secure login with email and password
- JWT token-based authentication
- Password hashing using bcrypt
- Duplicate email prevention
- Comprehensive error handling

## Getting Started

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Installation and Setup

1. Clone the repository:
```bash
git clone <your-repository-url>
cd Fast-Fingers-Backend
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

### Running the Application

1. Start the development server:
```bash
uvicorn main:app --reload
```

2. The API will be available at `http://127.0.0.1:8000`

3. Access the interactive API documentation at:
   - Swagger UI: `http://127.0.0.1:8000/docs`
   - ReDoc: `http://127.0.0.1:8000/redoc`

### Running Tests

To run the test suite:
```bash
python -m pytest
```

## API Endpoints

### `POST /sign_up`
Register a new user account.

**Request body:**
```json
{
  "full_name": "string",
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

### `GET /users/me`
Get current user information (requires valid JWT token).

**Headers:**
```
Authorization: Bearer {access_token}
```

**Response:**
```json
{
  "id": 1,
  "full_name": "string",
  "email": "string",
  "disabled": false
}
```

## Security

- Passwords are securely hashed using bcrypt
- Authentication tokens are JWTs with configurable expiration
- Input validation to prevent common security vulnerabilities

## Project Structure

- `main.py` - Contains the FastAPI application and endpoints
- `models.py` - Pydantic models for request/response validation
- `security.py` - Security utilities including password hashing and token creation
- `database.py` - Database implementation (in-memory for this example)
- `tests.py` - Test suite for API endpoints
- `requirements.txt` - Project dependencies
- `README.md` - Project documentation (this file)

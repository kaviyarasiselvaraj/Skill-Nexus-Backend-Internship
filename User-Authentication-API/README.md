# User Authentication API

## Project Description
This project is a REST API built using Python and Flask. It provides user registration, login, and secure profile access using JWT authentication.

## Technologies Used
- Python
- Flask
- MongoDB Atlas
- PyMongo
- JWT Authentication
- Werkzeug Password Hashing
- Postman

## Features
- User Registration
- Secure Password Hashing
- User Login
- JWT Token Generation
- Protected Profile Route
- Invalid Login Validation

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| POST | `/register` | Register a new user |
| POST | `/login` | Login and generate JWT token |
| GET | `/profile` | Access protected user profile |

## Installation

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file and configure:

```env
MONGO_URI=your_mongodb_connection_string
JWT_SECRET_KEY=your_secret_key
```

5. Run the application:

```bash
python app.py
```

## Testing
All API endpoints were tested successfully using Postman.

## Author
Kaviyarasi
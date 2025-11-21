FastAPI Authentication System (JWT + SQLModel + PostgreSQL)

This project is a complete authentication backend built using FastAPI, SQLModel, JWT, and OAuth2.
It supports:

✔️ User Registration

✔️ Secure Password Hashing (bcrypt)

✔️ Login with JWT Token

✔️ Protected Routes (Profile API)

✔️ PostgreSQL Database

✔️ Scalable project folder structure

Tech Stack 

| Component         | Technology                         |
| ----------------- | ---------------------------------- |
| Backend Framework | FastAPI                            |
| ORM               | SQLModel                           |
| Security          | JWT, OAuth2, Passlib               |
| Database          | PostgreSQL (or SQLite alternative) |
| Authentication    | Access Token (Bearer Token)        |


Configure Database

Inside database.py:
DATABASE_URL = "postgresql://fast_api_user:password@localhost:5432/fastapi_login"

You can also switch to SQLite by replacing the above with:
DATABASE_URL = "sqlite:///./users.db"


Run the FastAPI server
uvicorn app.main:app --reload


Authentication Flow
1️⃣ Register User

POST /register

Request Body
{
  "name": "John",
  "email": "john@example.com",
  "password": "secret123"
}

2️⃣ Login (Get JWT Token)

POST /login

Using OAuth2PasswordRequestForm, send:

username: email
password: password

Response
{
  "access_token": "your.jwt.token",
  "token_type": "bearer"
}

🛡️ Protected Route: Profile

GET /profile

Requires Bearer Token:

Authorization: Bearer <access_token>

Response:
{
  "name": "John",
  "email": "john@example.com"
}


Key Components Explained

1. user_model.py
Defines SQLModel for User table:

id

name

email (unique)

hashed_password



2. user_routes.py

Contains 3 API endpoints:

✔️ /register → Adds new user
✔️ /login → Validates credentials + generates JWT
✔️ /profile → Protected route, returns logged-in user info



3. auth.py

Handles:

Password hashing (bcrypt)

Verify password

Create JWT access token

Decode/validate JWT




4. dependencies.py

Provides:

DB session dependency

Token extraction using OAuth2

Get current logged-in user




5. database.py

Connects to PostgreSQL and creates tables.


requirements.txt

fastapi
sqlmodel
uvicorn
python-jose
passlib[bcrypt]
psycopg2


How to Use This Project

Register user → /register

Login → get access token

Use token to access /profile route

Expand project to include logout, refresh tokens, role-based authentication, etc.

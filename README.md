# Job Application Tracker

This is a full-stack web application designed for Placement Preparation. It allows users to manage and track their job applications.

## Features
- **User Authentication**: Register and login functionality.
- **Token-Based Authentication**: Secure REST APIs using tokens generated via Flask-Security.
- **CRUD Operations**: Create, Read, Update, and Delete job applications (Company, Role, Status, Notes).
- **Frontend Dashboard**: VueJS 3 powered single-page application for managing data seamlessly.

## Tech Stack
- **Backend**: Python, Flask, SQLAlchemy, Flask-Security
- **Frontend**: Vue 3, Vue Router, Axios, Pinia (optional)
- **Database**: SQLite (default configuration)

## Installation Steps

### Prerequisites
- Python 3.9+
- Node.js (v16+)
- npm or yarn

### 1. Backend Setup
1. Open a terminal and navigate to the `backend` directory.
2. It's recommended to create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the backend server:
   ```bash
   python app.py
   ```
   The backend will run on `http://localhost:5000`. The database `job_tracker.sqlite3` will be automatically generated.

### 2. Frontend Setup
1. Open a new terminal and navigate to the `frontend` directory.
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the Vite development server:
   ```bash
   npm run dev
   ```
4. Access the frontend app in your browser (usually at `http://localhost:5173`).

## API Documentation

The backend REST APIs are available under the `/api` prefix.

### Authentication Endpoints
- `POST /api/auth/register`
  - Body: `{ "email": "user@test.com", "password": "securepassword" }`
  - Returns: Success message
- `POST /api/auth/login`
  - Body: `{ "email": "user@test.com", "password": "securepassword" }`
  - Returns: `{ "token": "...", "email": "...", "id": ... }`

### Application Endpoints
*Requires `Authentication-Token` header for all requests.*

- `GET /api/applications`
  - Retrieves all job applications for the logged-in user.
- `POST /api/applications`
  - Body: `{ "company": "...", "role": "...", "status": "Applied", "notes": "..." }`
  - Creates a new application.
- `GET /api/applications/<id>`
  - Retrieves details of a specific application.
- `PUT /api/applications/<id>`
  - Body: `{ "company": "...", "role": "...", "status": "...", "notes": "..." }`
  - Updates an existing application.
- `DELETE /api/applications/<id>`
  - Deletes a specific application.

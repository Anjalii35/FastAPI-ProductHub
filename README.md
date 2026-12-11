# Anjali Tracker

A full-stack Product Management Application built using **FastAPI, React, and PostgreSQL**. Anjali Tracker allows users to manage product records through an interactive web interface and REST API.

## Features

- Create, view, update, and delete products (CRUD)
- Search products by ID, name, or description
- Sort product records
- Track product prices and quantities
- REST API built with FastAPI
- PostgreSQL database integration using SQLAlchemy
- React frontend with Axios

## Tech Stack

| Category | Technology |
|---|---|
| Frontend | React, Axios, CSS |
| Backend | Python, FastAPI, Pydantic |
| ORM | SQLAlchemy |
| Database | PostgreSQL |
| API Testing | Swagger UI |
| Server | Uvicorn |

## Project Structure

```text
FastAPI-demo-Proj/
│
├── main.py
├── database.py
├── databasse_models.py
├── models.py
├── requirements.txt
├── .env.example
├── .gitignore
│
└── frontend/
    ├── public/
    ├── src/
    │   ├── App.js
    │   ├── App.css
    │   ├── TaglineSection.js
    │   ├── TaglineSection.css
    │   ├── index.js
    │   └── index.css
    │
    └── package.json
```

## Getting Started

Follow these instructions to run the project locally.

### Prerequisites

- Python 3.10+
- Node.js and npm
- PostgreSQL

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd FastAPI-demo-Proj
```

### 2. Backend Setup

Create a Python virtual environment:

```bash
python -m venv myenv
```

Activate the environment.

**Windows PowerShell:**

```powershell
myenv\Scripts\Activate.ps1
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

### 3. Database Configuration

Create a PostgreSQL database.

Create a `.env` file in the root directory using `.env.example` as a reference.

Configure your database connection:

```env
DATABASE_URL=postgresql://USERNAME:PASSWORD@localhost:5432/DATABASE_NAME
```

Replace the placeholders with your PostgreSQL credentials and database name.

### 4. Run the Backend

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

Backend URL:

```text
http://localhost:8000
```

Interactive API documentation:

```text
http://localhost:8000/docs
```

### 5. Frontend Setup

Open another terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install frontend dependencies:

```bash
npm install
```

Start the React development server:

```bash
npm start
```

Frontend URL:

```text
http://localhost:3000
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/products` | Get all products |
| GET | `/product/{id}` | Get a product by ID |
| POST | `/products` | Create a product |
| PUT | `/products/{id}` | Update a product |
| DELETE | `/products/{id}` | Delete a product |

## Environment Variables

| Variable | Purpose |
|---|---|
| `DATABASE_URL` | PostgreSQL connection URL |
| `CORS_ORIGINS` | Comma-separated allowed frontend origins |
| `REACT_APP_API_URL` | Backend URL used by the React frontend |

## Author

**Anjali❤️**

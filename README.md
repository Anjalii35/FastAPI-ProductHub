# Anjali Tracker

A full-stack product management application built with **FastAPI**, **React**, and **PostgreSQL**. It lets users manage product records through a web interface and REST API.

## Features

- Create, view, update, and delete products (CRUD)
- Search products by ID, name, or description
- Sort product records
- Track product prices and quantities
- REST API built with FastAPI
- PostgreSQL database integration using SQLAlchemy
- React frontend with Axios

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React, Axios, CSS |
| Backend | Python, FastAPI, Pydantic |
| ORM | SQLAlchemy |
| Database | PostgreSQL |

## Project Structure

```text
FastAPI-demo-Proj/
├── main.py
├── database.py
├── databasse_models.py
├── models.py
├── requirements.txt
├── .env.example
└── frontend/
    ├── package.json
    ├── public/
    └── src/
```

## Run Locally

### Prerequisites

- Python 3.10+
- Node.js and npm
- PostgreSQL

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd FastAPI-demo-Proj
```

### 2. Configure the database

Create a PostgreSQL database, then copy `.env.example` to `.env` and set your own `DATABASE_URL`.

Example:

```env
DATABASE_URL=postgresql://USERNAME:PASSWORD@localhost:5432/DATABASE_NAME
CORS_ORIGINS=http://localhost:3000
```

Do not commit `.env` or share database credentials.

### 3. Start the backend

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies and start FastAPI:

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Backend: http://localhost:8000

Interactive API documentation: http://localhost:8000/docs

### 4. Start the frontend

Open a second terminal:

```bash
cd frontend
npm install
```

Copy `frontend/.env.example` to `frontend/.env` if you need to change the API URL, then run:

```bash
npm start
```

Frontend: http://localhost:3000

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

## Notes

- The database schema is created by the application when it starts.
- The application seeds a few sample products when the product table is empty.
- For deployment, configure environment variables in your hosting provider. Do not upload `.env` files, passwords, or database credentials.

# Book Management API

A RESTful API built with **FastAPI** for managing a collection of books. This project implements full CRUD operations (Create, Read, Update, Delete) and features a modular architecture.

## How to run the code

Follow these steps to set up and run.

### Step 1: Install Dependencies
To run the the program you need to install 2 packages, run this on your terminal to do so:
```bash
pip install fastapi uvicorn
```
### Step 2: Running the main
To start the main run this on your terminal:
```bash
python main.py
```

### Step 3: Test it
Open the browser and copy paste this as a URL: http://localhost:8000/docs

This will open Swagger UI, where you can manually test all endpoints. Postman can be used too.

**Quick Copy-Paste for POST /books:**
```json
{
  "title": "Testing",
  "author": "Suliman Belaid",
  "isbn": "1234",
  "publication_year": 2025,
  "genre": "Technology"
}
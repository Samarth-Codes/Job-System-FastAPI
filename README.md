# Async Job Processing System

A FastAPI backend that handles asynchronous job processing with status tracking and persistence.

## Features
- Async job processing using FastAPI background tasks
- Job lifecycle: pending → in_progress → completed / failed
- SQLite database with SQLAlchemy
- RESTful API design
- Error handling for invalid job IDs and failures

---

## Setup & Run

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/fastapi-background-job-system.git
cd job-processing-system
```

### 2. Create virtual environment (optional)
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the server
```bash
uvicorn main:app --reload
```

### 5. Open API docs
```bash
http://127.0.0.1:8000/docs
```

---

## API Endpoints
- POST /jobs → Create job  
- GET /jobs/{id} → Get job status  
- GET /jobs → List all jobs  

---

## Example Flow
1. Create a job  
2. Immediately check → `in_progress`  
3. After delay → `completed` or `failed`  

---

## Project Structure
- main.py → API routes  
- models.py → DB models  
- database.py → DB config  
- schemas.py → request/response models  
- services/job_service.py → async processing logic  

---

## Postman Collection
Included in the repo: `postman_collection.json`

---

## Assumptions & Design Decisions

- SQLite is used for simplicity and easy local setup  
- RESTful routing via `/jobs/{id}` for clean resource access  
- BackgroundTasks + asyncio used for async processing  
- Random failure simulation added to demonstrate real-world scenarios  
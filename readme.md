# Smart Task Analyzer

Smart Task Analyzer is a lightweight full-stack application that prioritizes tasks based on urgency, importance, effort, and dependency structure.  
The project includes a Django REST API backend and a minimal HTML/CSS/JavaScript frontend.

The system accepts a list of tasks in JSON format, computes a score for each task using a custom scoring algorithm, and returns an ordered list of tasks based on priority.

---

## 1. Features

### Backend (Django)

- REST API built with Django and Django REST Framework
- Custom scoring algorithm
- Task validation using serializers
- Circular dependency detection
- Two endpoints:
  - `POST /api/tasks/analyze/`
  - `POST /api/tasks/suggest/`
- CORS enabled for frontend integration

### Frontend

- Minimal and clean UI
- Textarea input for JSON tasks
- Simple JavaScript to send a POST request and render results
- No external libraries required

---

## 2. Project Structure

```
task-analyzer/
├── backend/
│   ├── manage.py
│   ├── requirements.txt
│   ├── task_analyzer/
│   │   ├── __init__.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   └── tasks/
│       ├── __init__.py
│       ├── models.py
│       ├── serializers.py
│       ├── scoring.py
│       ├── views.py
│       ├── urls.py
│       └── tests.py
│
├── frontend/
│   ├── index.html
│   ├── styles.css
│   └── script.js
│
└── README.md
```

This structure follows the format required in the assignment documentation.

---

## 3. Scoring Logic

Each task is scored using the following parameters:

### Urgency

- Based on remaining days until due date
- Overdue tasks are treated with highest urgency

### Importance

- Weighted directly from the `importance` value provided

### Effort (Estimated Hours)

- Lower effort yields higher score

### Dependencies

- Tasks with more dependent tasks receive a higher score

The final score is a weighted combination of all parameters.  
Each task includes an explanation string breaking down the scoring components.

---

## 4. Running the Backend

### Setup

```
cd backend
python -m venv venv
venv\Scripts\activate        (Windows)
source venv/bin/activate     (Mac/Linux)
pip install -r requirements.txt
python manage.py migrate
```

### Start the Server

```
python manage.py runserver
```

Backend runs on:

```
http://127.0.0.1:8000/
```

---

## 5. Running the Frontend

### Option A: Using Live Server (recommended)

- Open `frontend/index.html` in VS Code
- Right-click → “Open With Live Server”

Your frontend will run on:

```
http://127.0.0.1:5500/
```

### Option B: Python HTTP server

```
cd frontend
python -m http.server 8001
```

Open:

```
http://127.0.0.1:8001/
```

---

## 6. API Usage

### POST /api/tasks/analyze/?strategy=smart

Request body example:

```json
[
  {
    "id": 0,
    "title": "Fix login bug",
    "due_date": "2025-11-30",
    "estimated_hours": 3,
    "importance": 8,
    "dependencies": []
  }
]
```

Response format:

- Task list sorted by score
- Score and explanation
- Cycle detection flag
- Strategy used

### POST /api/tasks/suggest/

Returns the top 3 recommended tasks.

---

## 7. Running Tests

```
python manage.py test tasks
```

Test cases include:

- Score calculation
- Overdue urgency behavior
- Circular dependency detection

---

## 8. Author

Name: Sahil  
Email: (sahilver21430@gmail.com)  
GitHub: ( https://github.com/Sahilver08 )  
LinkedIn: ( https://www.linkedin.com/in/sahil-verma-70b8a0238/ )

---

# End of Documentation

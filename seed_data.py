"""
LearnHub Comprehensive Database Seeder
Seeds rich, complete courses with runnable code, practical lessons, and quizzes across multiple programming disciplines.
"""

from seed_courses_extra import get_extra_courses
from seed_courses_nontech import get_non_technical_courses


def get_seed_data():
    """Returns users, courses, lessons, and quizzes with complete code content."""
    
    users = [
        {
            "name": "Platform Admin",
            "email": "admin@example.com",
            "password": "ChangeMe123!",
            "role": "admin"
        },
        {
            "name": "SIVA PRASATH . P",
            "email": "psivaprasath70@gmail.com",
            "password": "Password123!",
            "role": "student"
        },
        {
            "name": "Dr. Sarah Jenkins",
            "email": "sarah.jenkins@learnhub.com",
            "password": "InstructorPass123!",
            "role": "instructor"
        },
        {
            "name": "Alex Rivera",
            "email": "alex.rivera@learnhub.com",
            "password": "InstructorPass123!",
            "role": "instructor"
        },
        {
            "name": "Maya Patel",
            "email": "maya.patel@learnhub.com",
            "password": "InstructorPass123!",
            "role": "instructor"
        }
    ]

    courses = [
        # COURSE 1: PYTHON
        {
            "title": "Python Programming Masterclass: From Zero to Hero",
            "category": "Python",
            "level": "Beginner",
            "price": 0.0,
            "instructor_email": "sarah.jenkins@learnhub.com",
            "description": "Master modern Python programming from syntax fundamentals to building full-featured scripts, Object-Oriented software, and real-world projects. Includes complete runnable code snippets.",
            "lessons": [
                {
                    "title": "1. Python Fundamentals: Variables, Data Types & Control Flow",
                    "video_url": "https://www.youtube.com/watch?v=kqtD5dpn9C8",
                    "content": """# Python Fundamentals: Variables, Data Types & Control Flow

Welcome to Python programming! Python is celebrated for its clean, readable syntax and immense versatility. In this lesson, we explore core syntax, variables, data structures, and conditional logic with working code.

---

### 1. Variables & Primitive Data Types

Python is dynamically typed—no need to declare types explicitly:

```python
# Strings, Integers, Floats, and Booleans
student_name = "Alex"
age = 24
gpa = 3.85
is_enrolled = True

# Formatted strings (f-strings)
greeting = f"Student: {student_name}, Age: {age}, GPA: {gpa}"
print(greeting)
print(f"Data types: {type(student_name)}, {type(age)}, {type(gpa)}, {type(is_enrolled)}")
```

---

### 2. Core Collections: Lists, Tuples, Dictionaries, Sets

```python
# Lists (mutable, ordered)
skills = ["Python", "SQL", "Flask"]
skills.append("JavaScript")
print("First skill:", skills[0])

# Dictionaries (key-value pairs)
student_profile = {
    "name": "Alex",
    "track": "Computer Science",
    "completed_credits": 78
}
student_profile["status"] = "Active"
print("Track:", student_profile.get("track"))

# Tuples (immutable) & Sets (unique items)
screen_coords = (1920, 1080)
unique_tags = set(["python", "backend", "python", "data"])
print("Unique tags:", unique_tags)
```

---

### 3. Conditional Flow & Loops

```python
# If / Elif / Else
score = 88
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else:
    grade = "C"
print(f"Final Grade: {grade}")

# For loop with enumerate and List Comprehension
languages = ["Python", "TypeScript", "Go", "Rust"]
for index, lang in enumerate(languages, start=1):
    print(f"{index}. {lang}")

# Clean list comprehension
uppercase_langs = [lang.upper() for lang in languages]
print("Uppercase:", uppercase_langs)
```

---

### Practice Exercise
Write a Python script that takes a list of temperatures in Celsius `[0, 15, 22, 30, 38]` and converts them to Fahrenheit using the formula `(C * 9/5) + 32` via a list comprehension."""
                },
                {
                    "title": "2. Functions, Modular Design & Lambdas",
                    "video_url": "https://www.youtube.com/watch?v=9Os0o3wzS_I",
                    "content": """# Functions, Modular Design & Lambdas

Functions are the primary building blocks of reusable, maintainable code. In this lesson, we master argument passing, keyword arguments, default parameters, variable-length arguments (`*args`, `**kwargs`), and lambda functions.

---

### 1. Defining Functions with Type Hints & Docstrings

```python
def calculate_grade_average(scores: list[float], weight: float = 1.0) -> float:
    \"\"\"Calculates weighted average of scores.\"\"\"
    if not scores:
        return 0.0
    total = sum(scores)
    average = (total / len(scores)) * weight
    return round(average, 2)

test_scores = [85.5, 92.0, 78.0, 94.5]
result = calculate_grade_average(test_scores)
print(f"Average: {result}")
```

---

### 2. Flexible Arguments: *args and **kwargs

```python
def create_course_report(course_name: str, *students: str, **metrics) -> dict:
    \"\"\"Flexible function accepting variable students and metric flags.\"\"\"
    report = {
        "course": course_name,
        "enrolled_count": len(students),
        "student_roster": list(students),
        "metrics": metrics
    }
    return report

summary = create_course_report(
    "Python 101",
    "Alice", "Bob", "Charlie",
    passing_rate=95.4,
    instructor="Dr. Sarah"
)
print("Generated Report:", summary)
```

---

### 3. Lambda Functions & Higher-Order Functions (`map`, `filter`, `sorted`)

```python
products = [
    {"name": "Laptop", "price": 1200},
    {"name": "Mouse", "price": 25},
    {"name": "Monitor", "price": 300},
    {"name": "Keyboard", "price": 75}
]

# Sort by price ascending using lambda
sorted_products = sorted(products, key=lambda item: item["price"])
print("Sorted by price:", sorted_products)

# Filter items over $100
premium_items = list(filter(lambda item: item["price"] > 100, products))
print("Premium items:", premium_items)
```"""
                },
                {
                    "title": "3. Object-Oriented Programming (OOP) in Python",
                    "video_url": "https://www.youtube.com/watch?v=JeznW_7DlB0",
                    "content": """# Object-Oriented Programming (OOP) in Python

OOP lets you model real-world concepts into software classes, encapsulating state (attributes) and behavior (methods), while leveraging inheritance and polymorphism.

---

### 1. Class Declaration, Attributes & Methods

```python
class Course:
    platform_name = "LearnHub"  # Class attribute

    def __init__(self, title: str, category: str, instructor: str):
        self.title = title            # Instance attributes
        self.category = category
        self.instructor = instructor
        self.students = []
        self._is_active = True        # Protected attribute

    def enroll_student(self, student_name: str) -> bool:
        if student_name not in self.students:
            self.students.append(student_name)
            print(f"Enrolled {student_name} into {self.title}.")
            return True
        return False

    def get_summary(self) -> str:
        return f"{self.title} ({self.category}) - {len(self.students)} students enrolled"

    def __repr__(self) -> str:
        return f"<Course: {self.title}>"

# Instantiating and using objects
py_course = Course("Python OOP", "Software Engineering", "Dr. Jenkins")
py_course.enroll_student("Siva")
py_course.enroll_student("Alice")
print(py_course.get_summary())
```

---

### 2. Inheritance & Method Overriding (Polymorphism)

```python
class PremiumCourse(Course):
    def __init__(self, title: str, category: str, instructor: str, price: float, certificate: bool = True):
        super().__init__(title, category, instructor)
        self.price = price
        self.certificate = certificate

    # Method override
    def get_summary(self) -> str:
        base_summary = super().get_summary()
        return f"{base_summary} | Price: ${self.price:.2f} | Certificate: {'Yes' if self.certificate else 'No'}"

bootcamp = PremiumCourse("Python Masterclass", "Programming", "Dr. Jenkins", 49.99)
bootcamp.enroll_student("Siva")
print(bootcamp.get_summary())
```"""
                },
                {
                    "title": "4. File I/O, JSON Processing & Error Handling",
                    "video_url": "https://www.youtube.com/watch?v=NIWwJbo-9_8",
                    "content": """# File I/O, JSON Processing & Error Handling

Robust applications handle file storage and errors gracefully without crashing. Here we learn context managers (`with open`) and `try-except-finally` constructs.

---

### 1. Graceful Error Handling (`try / except / else / finally`)

```python
def safe_divide(numerator: float, denominator: float) -> float:
    try:
        result = numerator / denominator
    except ZeroDivisionError:
        print("Warning: Attempted division by zero! Returning 0.0.")
        return 0.0
    except TypeError as err:
        print(f"Type error encountered: {err}")
        return 0.0
    else:
        print("Division successful.")
        return result
    finally:
        print("Cleanup operations completed.")

print("Result 1:", safe_divide(10, 2))
print("Result 2:", safe_divide(10, 0))
```

---

### 2. Working with JSON and Files

```python
import json

app_config = {
    "app_name": "LearnHub App",
    "version": "2.4.0",
    "features": ["courses", "quizzes", "progress_tracking"],
    "database": {"type": "sqlite", "filename": "learnhub.db"}
}

# Serializing to JSON String
json_payload = json.dumps(app_config, indent=2)
print("Serialized JSON:\\n", json_payload)

# Parsing JSON String back to Python Dict
parsed_data = json.loads(json_payload)
print("Application Name:", parsed_data["app_name"])
print("Active Features:", ", ".join(parsed_data["features"]))
```"""
                },
                {
                    "title": "5. Capstone Project: CLI Task Manager & Storage",
                    "video_url": "https://www.youtube.com/watch?v=pTB0EiLXUC8",
                    "content": """# Capstone Project: CLI Task & Course Manager

In this capstone lesson, we combine functions, OOP, list manipulation, and data persistence into a complete CLI Task Manager application.

```python
import json
from datetime import datetime

class Task:
    def __init__(self, title: str, category: str = "General"):
        self.title = title
        self.category = category
        self.completed = False
        self.created_at = datetime.utcnow().strftime("%Y-%m-%d %H:%M")

    def to_dict(self):
        return {
            "title": self.title,
            "category": self.category,
            "completed": self.completed,
            "created_at": self.created_at
        }

class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, title: str, category: str = "General"):
        task = Task(title, category)
        self.tasks.append(task)
        print(f"Task added: '{title}' [{category}]")

    def complete_task(self, index: int):
        if 0 <= index < len(self.tasks):
            self.tasks[index].completed = True
            print(f"Marked task #{index + 1} as completed!")
        else:
            print("Invalid task index.")

    def list_tasks(self):
        print("\\n=== Your Tasks ===")
        if not self.tasks:
            print("No tasks found.")
            return
        for i, t in enumerate(self.tasks):
            status = "✓" if t.completed else " "
            print(f"{i + 1}. [{status}] {t.title} ({t.category}) - {t.created_at}")

# Demo execution
manager = TaskManager()
manager.add_task("Complete Lesson 1 on Python Basics", "Study")
manager.add_task("Build Flask backend REST API", "Project")
manager.complete_task(0)
manager.list_tasks()
```

Run this in your Python terminal or our interactive code runner!"""
                }
            ],
            "quizzes": [
                {
                    "title": "Python Mutability & Reference Tracing Quiz",
                    "question": """What is the output of the following Python code snippet?

```python
numbers = [10, 20, 30]
alias = numbers
alias.append(40)
print(len(numbers))
```""",
                    "option_a": "3",
                    "option_b": "4",
                    "option_c": "AttributeError",
                    "option_d": "IndexError",
                    "correct_option": "B",
                    "explanation": "In Python, lists are mutable objects. The assignment `alias = numbers` creates an alias pointing to the same list in memory. Therefore, appending to `alias` also modifies `numbers`, so `len(numbers)` is 4."
                },
                {
                    "title": "Python List Comprehensions & Filtering Quiz",
                    "question": """What is the exact output of this list comprehension?

```python
values = [x * 2 for x in range(5) if x % 2 == 1]
print(values)
```""",
                    "option_a": "[2, 6]",
                    "option_b": "[0, 2, 4]",
                    "option_c": "[1, 3]",
                    "option_d": "[2, 4, 6, 8]",
                    "correct_option": "A",
                    "explanation": "`range(5)` yields 0, 1, 2, 3, 4. The condition `x % 2 == 1` filters odd numbers (1 and 3). Multiplying each by 2 yields `[1*2, 3*2]` which is `[2, 6]`."
                },
                {
                    "title": "Python OOP & Inheritance Quiz",
                    "question": """What does the following Python OOP code output?

```python
class Animal:
    def sound(self):
        return "Generic"

class Dog(Animal):
    def sound(self):
        return super().sound() + " -> Bark"

rover = Dog()
print(rover.sound())
```""",
                    "option_a": "Bark",
                    "option_b": "Generic -> Bark",
                    "option_c": "Generic",
                    "option_d": "TypeError: super() takes no arguments",
                    "correct_option": "B",
                    "explanation": "`super().sound()` executes `Animal.sound()` which returns `'Generic'`, and `Dog.sound()` appends `' -> Bark'`, giving `'Generic -> Bark'`."
                },
                {
                    "title": "Python Exception Handling & Finally Quiz",
                    "question": """What does the following error handling script print?

```python
def check_val(x):
    try:
        if x < 0:
            raise ValueError("Negative")
        return "Valid"
    except ValueError:
        return "Caught"
    finally:
        print("Done", end=" ")

result = check_val(-5)
print(result)
```""",
                    "option_a": "Caught",
                    "option_b": "Done Caught",
                    "option_c": "Caught Done",
                    "option_d": "Negative Done",
                    "correct_option": "B",
                    "explanation": "The `finally` block ALWAYS executes before a function returns. Here `finally` prints `'Done '` first, and then the returned value `'Caught'` is printed by the outer `print(result)`."
                }
            ]
        },

        # COURSE 2: FLASK & WEB DEV
        {
            "title": "Full-Stack Web Development with Flask & Python",
            "category": "Web Development",
            "level": "Intermediate",
            "price": 49.99,
            "instructor_email": "alex.rivera@learnhub.com",
            "description": "Build production-ready, secure, and dynamic web applications. Covers Flask routing, Jinja2 templating, SQLAlchemy ORM, user authentication, and REST API architecture.",
            "lessons": [
                {
                    "title": "1. Flask Architecture, Application Factory & Routing",
                    "video_url": "https://www.youtube.com/watch?v=Z1RJmh_OqeA",
                    "content": """# Flask Architecture & Dynamic Routing

Flask is a lightweight, elegant WSGI micro-framework for Python. It provides solid routing, request handling, and templating foundations without imposing rigid constraints.

---

### 1. Minimal Flask Application

```python
from flask import Flask, jsonify, request

app = Flask(__name__)

# Basic route
@app.route("/")
def home():
    return "<h1>Welcome to LearnHub Web App</h1>"

# Dynamic route with path parameter and type converter
@app.route("/user/<int:user_id>")
def get_user_profile(user_id: int):
    return jsonify({
        "status": "success",
        "user_id": user_id,
        "role": "student"
    })

# Route with query parameters: /search?q=python&limit=10
@app.route("/search")
def search():
    query = request.args.get("q", "")
    limit = request.args.get("limit", default=10, type=int)
    return jsonify({
        "search_query": query,
        "results_limit": limit,
        "status": "ok"
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)
```"""
                },
                {
                    "title": "2. Jinja2 Templating & Dynamic HTML Views",
                    "video_url": "https://www.youtube.com/watch?v=mCy52I4exTU",
                    "content": """# Jinja2 Templating & Layout Inheritance

Jinja2 bridges Python backend logic with client-side HTML, providing variable substitution, conditional rendering, loops, and template inheritance.

---

### 1. Layout Inheritance (`base.html` pattern)

In your base template:
```html
<!-- templates/base.html -->
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>{% block title %}LearnHub{% endblock %}</title>
  <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
</head>
<body>
  <header>
    <nav><a href="{{ url_for('index') }}">Home</a></nav>
  </header>
  <main class="container">
    {% with messages = get_flashed_messages(with_categories=true) %}
      {% for cat, msg in messages %}
        <div class="alert alert-{{ cat }}">{{ msg }}</div>
      {% endfor %}
    {% endwith %}
    {% block content %}{% endblock %}
  </main>
</body>
</html>
```

### 2. Child Template Rendering

```html
<!-- templates/courses.html -->
{% extends "base.html" %}
{% block title %}Course Catalog | LearnHub{% endblock %}

{% block content %}
<h2>Available Courses ({{ courses|length }})</h2>
<div class="grid">
  {% for course in courses %}
    <div class="card">
      <h3>{{ course.title }}</h3>
      <p>{{ course.description }}</p>
      <span class="badge">{{ course.level }}</span>
      <a href="{{ url_for('course_detail', course_id=course.id) }}">Enroll Now</a>
    </div>
  {% else %}
    <p>No courses available right now.</p>
  {% endfor %}
</div>
{% endblock %}
```"""
                },
                {
                    "title": "3. SQLAlchemy Database Integration & Relationships",
                    "video_url": "https://www.youtube.com/watch?v=44PvX0Yv368",
                    "content": """# SQLAlchemy Database Integration & Relationships

Flask-SQLAlchemy provides an Object Relational Mapper (ORM), letting you interact with SQL databases using Python classes instead of writing raw SQL strings.

---

### 1. Declaring Relational Models

```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///learnhub.db"
db = SQLAlchemy(app)

class Instructor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    courses = db.relationship("Course", backref="author", lazy=True)

class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    instructor_id = db.Column(db.Integer, db.ForeignKey("instructor.id"), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# Querying with SQLAlchemy
with app.app_context():
    db.create_all()
    # Inserting
    prof = Instructor(name="Dr. Sarah", email="sarah@example.com")
    db.session.add(prof)
    db.session.commit()

    # Querying
    found_prof = Instructor.query.filter_by(email="sarah@example.com").first()
    print("Found Instructor:", found_prof.name)
```"""
                },
                {
                    "title": "4. Building RESTful APIs with Flask & JSON",
                    "video_url": "https://www.youtube.com/watch?v=GMppyAPbLYk",
                    "content": """# Building RESTful APIs with Flask & JSON

RESTful APIs power modern frontend frameworks (React, Vue) and mobile apps. Learn how to structure clean GET, POST, PUT, and DELETE endpoints with standard HTTP status codes.

---

### 1. API Endpoints Implementation

```python
from flask import Flask, jsonify, request, abort

app = Flask(__name__)

# In-memory data store for demonstration
COURSES_DB = [
    {"id": 1, "title": "Python Basics", "category": "Python", "published": True},
    {"id": 2, "title": "Flask Web Dev", "category": "Web Dev", "published": True}
]

@app.route("/api/v1/courses", methods=["GET"])
def get_all_courses():
    \"\"\"List courses with optional category filter.\"\"\"
    cat = request.args.get("category")
    if cat:
        filtered = [c for c in COURSES_DB if c["category"].lower() == cat.lower()]
        return jsonify({"data": filtered, "count": len(filtered)}), 200
    return jsonify({"data": COURSES_DB, "count": len(COURSES_DB)}), 200

@app.route("/api/v1/courses", methods=["POST"])
def create_course_api():
    \"\"\"Create new course from JSON payload.\"\"\"
    payload = request.get_json()
    if not payload or "title" not in payload:
        return jsonify({"error": "Missing required field: title"}), 400

    new_course = {
        "id": len(COURSES_DB) + 1,
        "title": payload["title"],
        "category": payload.get("category", "General"),
        "published": payload.get("published", False)
    }
    COURSES_DB.append(new_course)
    return jsonify({"message": "Course created", "data": new_course}), 201
```"""
                }
            ],
            "quizzes": [
                {
                    "title": "Flask Dynamic Routing & Path Converters Quiz",
                    "question": """Consider this Flask dynamic route definition:

```python
@app.route("/user/<int:user_id>")
def show_user(user_id):
    return f"User ID: {user_id}"
```

What HTTP status code does Flask return if a client requests `GET /user/alice`?""",
                    "option_a": "200 OK",
                    "option_b": "500 Internal Server Error",
                    "option_c": "404 Not Found",
                    "option_d": "400 Bad Request",
                    "correct_option": "C",
                    "explanation": "Because `user_id` has the `<int:user_id>` converter, requests with non-integer strings like `'alice'` fail to match this route pattern, causing Flask to return a standard `404 Not Found`."
                },
                {
                    "title": "Flask Request Data & JSON Parsing Quiz",
                    "question": "Which Flask method/attribute safely extracts incoming JSON from a POST request payload without raising a crash if the Content-Type is invalid?",
                    "option_a": "request.get_json(silent=True)",
                    "option_b": "request.json()",
                    "option_c": "request.form.get_json()",
                    "option_d": "request.data.to_dict()",
                    "correct_option": "A",
                    "explanation": "`request.get_json(silent=True)` parses JSON and returns `None` if payload parsing fails or headers are incorrect, rather than raising a 400 BadRequest error."
                },
                {
                    "title": "SQLAlchemy Cascading Deletes Quiz",
                    "question": """In a Flask-SQLAlchemy relationship:

```python
lessons = db.relationship("Lesson", backref="course", cascade="all, delete-orphan")
```

What happens when a `Course` record is deleted from the database?""",
                    "option_a": "Associated lessons remain with course_id set to NULL",
                    "option_b": "All associated lessons are automatically deleted",
                    "option_c": "Database raises an IntegrityError",
                    "option_d": "Lessons are moved to an archive table",
                    "correct_option": "B",
                    "explanation": "`cascade='all, delete-orphan'` instructs SQLAlchemy to automatically cascade deletions to all child `Lesson` records belonging to the parent `Course`."
                }
            ]
        },

        # COURSE 3: JAVASCRIPT & FRONTEND
        {
            "title": "Modern JavaScript & Interactive Web UI",
            "category": "JavaScript",
            "level": "Beginner",
            "price": 0.0,
            "instructor_email": "alex.rivera@learnhub.com",
            "description": "Level up from JavaScript fundamentals to modern ES6+, DOM manipulation, asynchronous programming (Promises & async/await), and event-driven interfaces.",
            "lessons": [
                {
                    "title": "1. ES6+ Modern JavaScript Syntax",
                    "video_url": "https://www.youtube.com/watch?v=NCwa_xi0Uuc",
                    "content": """# Modern JavaScript (ES6+) Syntax

Modern JavaScript brings expressive features including arrow functions, destructuring, template literals, and default parameters.

---

### 1. Variables (`const` / `let`) & Arrow Functions

```javascript
// Prefer const, use let only when variable will be reassigned
const courseName = "Modern JavaScript";
let enrollmentCount = 120;
enrollmentCount += 1;

// Arrow function with implicit return
const calculateDiscount = (price, discountPercent = 10) => 
  price - (price * (discountPercent / 100));

console.log("Discounted price:", calculateDiscount(100, 20)); // 80
```

---

### 2. Destructuring & Spread Operator

```javascript
const course = {
  id: 101,
  title: "Frontend Mastery",
  instructor: {
    name: "Alex Rivera",
    role: "Senior Engineer"
  },
  tags: ["javascript", "web", "dom"]
};

// Object destructuring with nested properties
const { title, instructor: { name: instructorName } } = course;
console.log(`Course: ${title} taught by ${instructorName}`);

// Array spread and rest operators
const baseTags = ["html", "css"];
const allTags = [...baseTags, ...course.tags, "react"];
console.log("All tags:", allTags);
```"""
                },
                {
                    "title": "2. DOM Manipulation & Event Handling",
                    "video_url": "https://www.youtube.com/watch?v=y17RuWkWdn8",
                    "content": """# DOM Manipulation & Event Handling

The Document Object Model (DOM) lets JavaScript dynamically inspect, create, modify, and style HTML elements in response to user events.

---

### 1. Selecting and Updating Elements

```javascript
// Selecting elements
const mainHeading = document.querySelector("#main-title");
const courseCards = document.querySelectorAll(".course-card");

// Dynamic content creation
function addCourseToList(courseTitle, category) {
  const container = document.getElementById("course-container");
  
  const card = document.createElement("article");
  card.className = "course-card";
  card.innerHTML = `
    <span class="badge">${category}</span>
    <h3>${courseTitle}</h3>
    <button class="btn-enroll">Enroll Now</button>
  `;
  
  // Attach event listener directly
  card.querySelector(".btn-enroll").addEventListener("click", (e) => {
    e.target.textContent = "✓ Enrolled!";
    e.target.disabled = true;
  });
  
  container.appendChild(card);
}
```"""
                },
                {
                    "title": "3. Asynchronous JavaScript: Fetch, Promises & Async/Await",
                    "video_url": "https://www.youtube.com/watch?v=PoRJizFvM7s",
                    "content": """# Asynchronous JavaScript: Fetch API & Async/Await

Handling network requests without freezing the UI requires asynchronous programming. Learn to work with Promises and modern `async/await` with `try/catch`.

---

### 1. Consuming REST APIs with Fetch and Async/Await

```javascript
async function loadCourseData(endpointUrl) {
  try {
    console.log("Fetching courses from server...");
    const response = await fetch(endpointUrl, {
      method: "GET",
      headers: { "Content-Type": "application/json" }
    });

    if (!response.ok) {
      throw new Error(`HTTP error! Status code: ${response.status}`);
    }

    const payload = await response.json();
    console.log("Successfully fetched:", payload);
    return payload.data;
  } catch (error) {
    console.error("Network or parsing error:", error.message);
    return [];
  }
}

// Example usage
loadCourseData("/api/v1/courses").then(courses => {
  console.log(`Rendered ${courses.length} courses to the UI.`);
});
```"""
                }
            ],
            "quizzes": [
                {
                    "title": "JavaScript Arrow Functions & Lexical Scope Quiz",
                    "question": """What does the following JavaScript code output?

```javascript
const user = {
  name: "Alex",
  greet: () => {
    return `Hello, ${this.name}`;
  }
};
console.log(user.greet());
```""",
                    "option_a": "Hello, Alex",
                    "option_b": "Hello, undefined",
                    "option_c": "ReferenceError",
                    "option_d": "TypeError",
                    "correct_option": "B",
                    "explanation": "Arrow functions do not have their own `this` binding; they capture `this` from the enclosing outer scope (global/window), where `this.name` is undefined."
                },
                {
                    "title": "JavaScript Async Event Loop Order Quiz",
                    "question": """What is the exact order of numbers printed to the console?

```javascript
console.log(1);
setTimeout(() => console.log(2), 0);
Promise.resolve().then(() => console.log(3));
console.log(4);
```""",
                    "option_a": "1, 2, 3, 4",
                    "option_b": "1, 4, 2, 3",
                    "option_c": "1, 4, 3, 2",
                    "option_d": "1, 3, 4, 2",
                    "correct_option": "C",
                    "explanation": "Synchronous statements (1 and 4) execute first. Microtasks (Promise then callbacks, printing 3) run before macrotasks (setTimeout callbacks, printing 2), resulting in 1, 4, 3, 2."
                },
                {
                    "title": "JavaScript Array Reducer Quiz",
                    "question": """What does this JavaScript `reduce` expression evaluate to?

```javascript
const scores = [10, 20, 30];
const total = scores.reduce((sum, score) => sum + score, 100);
console.log(total);
```""",
                    "option_a": "60",
                    "option_b": "160",
                    "option_c": "100",
                    "option_d": "NaN",
                    "correct_option": "B",
                    "explanation": "The initial accumulator is set to 100. Adding each score sequentially: `100 + 10 = 110`, `110 + 20 = 130`, `130 + 30 = 160`."
                }
            ]
        },

        # COURSE 4: DATA SCIENCE & ANALYTICS
        {
            "title": "Data Science & Analytics with Python, NumPy & Pandas",
            "category": "Data Science",
            "level": "Intermediate",
            "price": 59.99,
            "instructor_email": "maya.patel@learnhub.com",
            "description": "Learn to extract insights from raw data using NumPy array computation, Pandas DataFrames, data cleaning, aggregation, and statistical visualization.",
            "lessons": [
                {
                    "title": "1. NumPy for Numerical Computing & Vectorization",
                    "video_url": "https://www.youtube.com/watch?v=QUT1VHiLmmI",
                    "content": """# NumPy for High-Performance Computing

NumPy forms the foundation of scientific computing in Python. It provides fast N-dimensional arrays (ndarray) with vectorized mathematical operations implemented in C.

---

### 1. Arrays, Shapes & Vectorized Math

```python
import numpy as np

# Creating 1D and 2D arrays
test_scores = np.array([78, 85, 92, 88, 95, 64, 79])
print("Original scores:", test_scores)
print("Mean score:", np.mean(test_scores))
print("Standard deviation:", round(np.std(test_scores), 2))

# Vectorized operation (fast element-wise math without loops)
curved_scores = test_scores + 5
print("Curved scores (+5):", curved_scores)

# Filtering with boolean masking
passing_scores = test_scores[test_scores >= 80]
print("Scores >= 80:", passing_scores)

# 2D Matrix operations
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("Matrix transpose:\\n", matrix.T)
```"""
                },
                {
                    "title": "2. Data Wrangling & Analysis with Pandas",
                    "video_url": "https://www.youtube.com/watch?v=vmEHCJofslg",
                    "content": """# Data Wrangling with Pandas

Pandas provides intuitive, high-performance data structures—primarily the **DataFrame** (tabular dataset) and **Series** (column).

---

### 1. Creating and Inspecting DataFrames

```python
import pandas as pd

# Creating DataFrame from a dictionary
data = {
    "student_id": [101, 102, 103, 104, 105],
    "name": ["Siva", "Aria", "Leo", "Maya", "Elena"],
    "course": ["Python", "Flask", "Python", "Data Science", "Python"],
    "score": [95, 88, 72, 91, 84],
    "completed": [True, True, False, True, True]
}

df = pd.DataFrame(data)
print("--- DataFrame Preview ---")
print(df.head())

# Filtering rows
top_students = df[df["score"] >= 85]
print("\\nTop Students (Score >= 85):\\n", top_students[["name", "course", "score"]])

# GroupBy Aggregation
course_stats = df.groupby("course")["score"].agg(["count", "mean", "max"])
print("\\nCourse Performance Statistics:\\n", course_stats)
```"""
                },
                {
                    "title": "3. End-to-End Exploratory Data Analysis (EDA)",
                    "video_url": "https://www.youtube.com/watch?v=xvqsFTUsOmc",
                    "content": """# Exploratory Data Analysis (EDA) Workflow

Learn the professional process of auditing data distributions, identifying outliers, handling missing values, and generating actionable insights.

```python
import pandas as pd
import numpy as np

# Sample learning analytics dataset
enrollment_data = {
    "student": ["Siva", "Sarah", "Alex", "John", "Priya", "Carlos"],
    "lessons_viewed": [12, 18, 5, 20, np.nan, 15],
    "quiz_score": [92, 98, 65, 89, 75, np.nan],
    "hours_spent": [8.5, 14.2, 3.0, 15.5, 9.0, 11.2]
}

df = pd.DataFrame(enrollment_data)

# 1. Inspecting missing values
print("Missing values per column:\\n", df.isnull().sum())

# 2. Imputing missing values with column median
df["lessons_viewed"].fillna(df["lessons_viewed"].median(), inplace=True)
df["quiz_score"].fillna(df["quiz_score"].mean(), inplace=True)

# 3. Computing correlation
correlation = df["hours_spent"].corr(df["quiz_score"])
print(f"Correlation between Hours Spent and Quiz Score: {correlation:.3f}")
```"""
                }
            ],
            "quizzes": [
                {
                    "title": "NumPy Array Broadcasting & Shapes Quiz",
                    "question": """What is the shape of the resulting array from adding `a` and `b`?

```python
import numpy as np
a = np.ones((3, 1))
b = np.ones((1, 4))
c = a + b
print(c.shape)
```""",
                    "option_a": "(3, 1)",
                    "option_b": "(1, 4)",
                    "option_c": "(3, 4)",
                    "option_d": "ValueError: operands could not be broadcast together",
                    "correct_option": "C",
                    "explanation": "According to NumPy broadcasting rules, any dimension of size 1 stretches to match the other array's corresponding dimension. `(3, 1)` and `(1, 4)` broadcast to `(3, 4)`."
                },
                {
                    "title": "Pandas Boolean Indexing Quiz",
                    "question": """Given the DataFrame `df`:

```python
import pandas as pd
df = pd.DataFrame({"score": [75, 88, 92, 60], "passed": [False, True, True, False]})
filtered = df[(df["score"] >= 80) & (df["passed"] == True)]
print(len(filtered))
```

What does `len(filtered)` return?""",
                    "option_a": "1",
                    "option_b": "2",
                    "option_c": "3",
                    "option_d": "4",
                    "correct_option": "B",
                    "explanation": "Only rows with scores 88 and 92 satisfy both `score >= 80` and `passed == True`. Hence `len(filtered)` is 2."
                },
                {
                    "title": "Handling Missing Values in Pandas Quiz",
                    "question": "Which Pandas statement replaces missing NaN values in column 'score' with the column's mean value directly in the DataFrame?",
                    "option_a": "df['score'].fillna(df['score'].mean(), inplace=True)",
                    "option_b": "df['score'].replace_nan(df['score'].avg())",
                    "option_c": "df['score'].dropna(mean=True)",
                    "option_d": "df['score'].impute('mean')",
                    "correct_option": "A",
                    "explanation": "`fillna(value, inplace=True)` replaces all missing `NaN` values with the provided mean and updates the DataFrame in-place without creating a new copy."
                }
            ]
        },

        # COURSE 5: SQL & DATABASES
        {
            "title": "SQL & Relational Database Design",
            "category": "Databases",
            "level": "Beginner",
            "price": 0.0,
            "instructor_email": "maya.patel@learnhub.com",
            "description": "Master SQL querying from core SELECT statements to advanced JOINs, grouping aggregations, constraints, indexing, and normalized database schema design.",
            "lessons": [
                {
                    "title": "1. SQL Queries: SELECT, WHERE, Filtering & Sorting",
                    "video_url": "https://www.youtube.com/watch?v=HXV3zeRR3h4",
                    "content": """# SQL Fundamentals: SELECT, Filtering & Ordering

Structured Query Language (SQL) is the global standard for interacting with relational database management systems (PostgreSQL, MySQL, SQLite).

---

### 1. Essential SELECT Statements

```sql
-- Retrieve all columns for active students
SELECT * FROM users 
WHERE role = 'student' 
ORDER BY created_at DESC;

-- Filtering with multiple conditions
SELECT title, category, level 
FROM courses 
WHERE published = 1 
  AND level IN ('Beginner', 'Intermediate')
ORDER BY title ASC
LIMIT 10;

-- Pattern matching with LIKE
SELECT name, email 
FROM users 
WHERE email LIKE '%@gmail.com';
```"""
                },
                {
                    "title": "2. Relational JOINs: Combining Multiple Tables",
                    "video_url": "https://www.youtube.com/watch?v=9yeOJ0ZMUYw",
                    "content": """# Relational JOINs: INNER, LEFT & Multi-Table Queries

Real databases normalize information across multiple tables. JOIN operations link these tables using foreign key relationships.

---

### 1. INNER JOIN vs LEFT JOIN

```sql
-- INNER JOIN: Only returns students enrolled in at least one course
SELECT 
    users.name AS student_name,
    courses.title AS course_title,
    enrollments.enrolled_at
FROM enrollments
INNER JOIN users ON enrollments.student_id = users.id
INNER JOIN courses ON enrollments.course_id = courses.id;

-- LEFT JOIN: Returns ALL courses, even if they have 0 enrolled students
SELECT 
    courses.id,
    courses.title,
    COUNT(enrollments.id) AS total_enrolled
FROM courses
LEFT JOIN enrollments ON courses.id = enrollments.course_id
GROUP BY courses.id, courses.title
ORDER BY total_enrolled DESC;
```"""
                },
                {
                    "title": "3. Aggregations, GROUP BY & Database Schema Design",
                    "video_url": "https://www.youtube.com/watch?v=ztHopE5Wnpc",
                    "content": """# Grouping Aggregations & Schema Design

Learn how to aggregate datasets, apply `HAVING` filters, and construct normalized database schemas with primary and foreign key constraints.

```sql
-- Aggregation with GROUP BY and HAVING
SELECT 
    category,
    COUNT(id) AS course_count,
    ROUND(AVG(price), 2) AS average_price
FROM courses
GROUP BY category
HAVING COUNT(id) >= 2;

-- Table Creation with Constraints
CREATE TABLE reviews (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_id INTEGER NOT NULL,
    user_id INTEGER NOT NULL,
    rating INTEGER CHECK(rating >= 1 AND rating <= 5),
    comment TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```"""
                }
            ],
            "quizzes": [
                {
                    "title": "SQL WHERE vs HAVING Filtering Quiz",
                    "question": """Consider this SQL query:

```sql
SELECT category, COUNT(*) 
FROM courses 
GROUP BY category 
HAVING COUNT(*) > 2;
```

Why must `HAVING` be used here instead of `WHERE`?""",
                    "option_a": "HAVING executes faster than WHERE",
                    "option_b": "WHERE cannot filter on aggregated values like COUNT(*)",
                    "option_c": "HAVING is required anytime GROUP BY is used",
                    "option_d": "WHERE only works on primary key columns",
                    "correct_option": "B",
                    "explanation": "The `WHERE` clause filters individual rows before aggregation occurs. Once rows are grouped, aggregate calculations like `COUNT(*)` can only be filtered using the `HAVING` clause."
                },
                {
                    "title": "SQL LEFT JOIN & NULL Preservation Quiz",
                    "question": "If table A has 5 records and table B has 3 records, which JOIN type guarantees that all 5 records from table A will appear in the query result, even if there is no match in table B?",
                    "option_a": "INNER JOIN",
                    "option_b": "CROSS JOIN",
                    "option_c": "LEFT JOIN",
                    "option_d": "RIGHT JOIN",
                    "correct_option": "C",
                    "explanation": "A `LEFT JOIN` (or `LEFT OUTER JOIN`) preserves all rows from the left table (`A`), filling columns from the right table (`B`) with `NULL` where no match exists."
                }
            ]
        },

        # COURSE 6: DATA STRUCTURES & ALGORITHMS
        {
            "title": "Data Structures & Algorithms in Python",
            "category": "Computer Science",
            "level": "Advanced",
            "price": 79.99,
            "instructor_email": "sarah.jenkins@learnhub.com",
            "description": "Prepare for technical interviews and build high-performance systems with essential data structures, Big-O algorithmic complexity, trees, graphs, and search/sort patterns.",
            "lessons": [
                {
                    "title": "1. Big-O Complexity & Two-Pointer Array Patterns",
                    "video_url": "https://www.youtube.com/watch?v=v4cd1O4zkGw",
                    "content": """# Big-O Complexity & Two-Pointer Array Patterns

Understanding time and space complexity is critical for scalable engineering. We analyze O(1), O(log n), O(n), and O(n^2) running times.

---

### 1. Two-Pointer Technique (Two Sum Sorted - O(n) Time, O(1) Space)

```python
def two_sum_sorted(numbers: list[int], target: int) -> list[int]:
    \"\"\"Finds two numbers in sorted list that sum to target using two pointers.\"\"\"
    left = 0
    right = len(numbers) - 1

    while left < right:
        current_sum = numbers[left] + numbers[right]
        if current_sum == target:
            return [left, right]
        elif current_sum < target:
            left += 1   # Need a larger sum
        else:
            right -= 1  # Need a smaller sum

    return []

sorted_array = [2, 7, 11, 15, 19, 28]
target_val = 26
print("Indices found:", two_sum_sorted(sorted_array, target_val))
# 7 + 19 = 26, indices: [1, 4]
```"""
                },
                {
                    "title": "2. Stacks, Queues & Balanced Parentheses Problem",
                    "video_url": "https://www.youtube.com/watch?v=wjI1WNcIntg",
                    "content": """# Stacks & Queues in Python

A **Stack** follows LIFO (Last-In, First-Out), while a **Queue** operates as FIFO (First-In, First-Out).

---

### 1. Stack Implementation: Valid Parentheses Validator

```python
def is_valid_parentheses(s: str) -> bool:
    stack = []
    brackets_map = {')': '(', '}': '{', ']': '['}

    for char in s:
        if char in brackets_map.values():
            stack.append(char)
        elif char in brackets_map:
            if not stack or stack.pop() != brackets_map[char]:
                return False

    return len(stack) == 0

print("Test '([]{})':", is_valid_parentheses("([]{})")) # True
print("Test '([)]':", is_valid_parentheses("([)]"))     # False
```"""
                },
                {
                    "title": "3. Binary Search & Tree Traversals",
                    "video_url": "https://www.youtube.com/watch?v=MFhxShGxHWc",
                    "content": """# Binary Search & Tree Traversals

Binary Search reduces lookup time from O(n) to O(log n) by halving the search space at every step.

```python
def binary_search(arr: list[int], target: int) -> int:
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1

items = [10, 23, 35, 48, 62, 77, 89, 99]
idx = binary_search(items, 62)
print(f"Value 62 found at index: {idx}")
```"""
                }
            ],
            "quizzes": [
                {
                    "title": "Binary Search Time Complexity Quiz",
                    "question": "What is the worst-case time complexity of Binary Search on a sorted array of size n?",
                    "option_a": "O(1)",
                    "option_b": "O(n)",
                    "option_c": "O(log n)",
                    "option_d": "O(n^2)",
                    "correct_option": "C",
                    "explanation": "Binary search repeatedly divides the search space in half with each comparison. The maximum number of divisions is log2(n), giving a worst-case time complexity of O(log n)."
                },
                {
                    "title": "Stack LIFO Architecture Quiz",
                    "question": "When parsing and validating nested brackets such as '{[()]}', which data structure is optimal due to its Last-In, First-Out (LIFO) property?",
                    "option_a": "Queue",
                    "option_b": "Stack",
                    "option_c": "Binary Tree",
                    "option_d": "Hash Table",
                    "correct_option": "B",
                    "explanation": "A Stack allows you to push opening brackets and pop the most recently opened bracket when a closing bracket is found, making it the canonical data structure for bracket validation."
                }
            ]
        }
    ]

    courses.extend(get_extra_courses())
    for c in courses:
        c.setdefault("course_type", "technical")
    courses.extend(get_non_technical_courses())
    return users, courses

"""
Additional 15 realistic programming, AI/ML, backend, frontend, DevOps, security,
Java, and C++ courses with complete runnable code examples and quizzes.
"""


def get_extra_courses():
    """Return 15 realistic courses with code-rich lessons and quizzes."""
    return [
        # 1. HTML5 & CSS3 (Free)
        {
            "title": "Responsive Web Design with Modern HTML5 & CSS3",
            "category": "HTML & CSS",
            "level": "Beginner",
            "price": 0.0,
            "instructor_email": "alex.rivera@learnhub.com",
            "description": "Build accessible, mobile-first websites using semantic HTML5, modern CSS Grid & Flexbox layouts, custom properties, and responsive media queries.",
            "lessons": [
                {
                    "title": "1. Semantic HTML5 Structure & Accessibility",
                    "video_url": "https://www.youtube.com/watch?v=kUMe1FH4CHE",
                    "content": """# Semantic HTML5 Structure & Accessibility

Semantic HTML elements clearly describe their meaning to both browsers and assistive technologies (screen readers).

---

### 1. Building an Accessible Course Landing Page

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>LearnHub — Semantic HTML5</title>
</head>
<body>
  <header>
    <nav aria-label="Main Navigation">
      <a href="/">LearnHub</a>
      <ul>
        <li><a href="#courses">Courses</a></li>
        <li><a href="#pricing">Pricing</a></li>
      </ul>
    </nav>
  </header>

  <main id="courses">
    <section aria-labelledby="featured-heading">
      <h1 id="featured-heading">Featured Engineering Tracks</h1>
      <article class="course-card">
        <h2>Responsive Web Design</h2>
        <p>Master Flexbox, CSS Grid, and accessible UI patterns.</p>
        <time datetime="2026-11-27">Updated Nov 2026</time>
      </article>
    </section>
  </main>

  <footer>
    <p>&copy; 2026 LearnHub Platform</p>
  </footer>
</body>
</html>
```"""
                },
                {
                    "title": "2. Modern Layouts with CSS Flexbox & Grid",
                    "video_url": "https://www.youtube.com/watch?v=JJSoEo8JSnc",
                    "content": """# Modern Layouts with CSS Flexbox & Grid

Combine **Flexbox** for one-dimensional alignment (navbars, button groups) with **CSS Grid** for responsive two-dimensional card layouts.

```css
:root {
  --brand: #4f46e5;
  --surface: #ffffff;
  --border: #e2e8f0;
  --radius: 14px;
}

.navbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
  padding: 1rem 2rem;
}

.course-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 1.5rem;
}

.card {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 1.5rem;
}
```"""
                },
                {
                    "title": "3. Responsive Design, Clamp Typography & Container Queries",
                    "video_url": "https://www.youtube.com/watch?v=srvUrASNj0s",
                    "content": """# Responsive Design & Fluid Typography

Use `clamp()` for smooth fluid typography without dozens of media breakpoints, and `@media` queries for adaptive layout shifts.

```css
.hero-title {
  /* Scales smoothly between 1.75rem and 3.25rem */
  font-size: clamp(1.75rem, 4vw, 3.25rem);
  line-height: 1.15;
}

.pricing-layout {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 2rem;
}

@media (max-width: 768px) {
  .pricing-layout {
    grid-template-columns: 1fr;
  }
}

@media (prefers-reduced-motion: reduce) {
  * {
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
  }
}
```"""
                }
            ],
            "quizzes": [
                {
                    "title": "CSS Grid Auto-Fit Columns Quiz",
                    "question": """What does this CSS Grid declaration achieve?

```css
grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
```""",
                    "option_a": "Forces exactly 3 fixed-width columns on all screens",
                    "option_b": "Creates as many columns >= 280px as fit the container, wrapping automatically",
                    "option_c": "Hides grid items smaller than 280px",
                    "option_d": "Sets row heights to 280px",
                    "correct_option": "B",
                    "explanation": "`repeat(auto-fit, minmax(280px, 1fr))` dynamically packs as many columns of at least 280px as fit the available width and expands them evenly (`1fr`)."
                },
                {
                    "title": "Semantic HTML5 Landmark Quiz",
                    "question": "Which HTML5 element represents self-contained content such as a blog post, forum card, or course summary that could stand independently?",
                    "option_a": "<div>",
                    "option_b": "<span>",
                    "option_c": "<article>",
                    "option_d": "<aside>",
                    "correct_option": "C",
                    "explanation": "The `<article>` element denotes independent, self-contained content that makes sense on its own."
                }
            ]
        },

        # 2. React 19 (Paid)
        {
            "title": "React 19 & Modern Component Architecture",
            "category": "React",
            "level": "Intermediate",
            "price": 54.99,
            "instructor_email": "alex.rivera@learnhub.com",
            "description": "Master modern React with functional components, hooks (`useState`, `useEffect`, `useMemo`), custom data-fetching hooks, Context state, and interactive UI patterns.",
            "lessons": [
                {
                    "title": "1. Components, Props & State with Hooks",
                    "video_url": "https://www.youtube.com/watch?v=SqcY0GlETPk",
                    "content": """# Components, Props & State with Hooks

Build predictable UI components by lifting state cleanly and deriving values rather than duplicating state.

```jsx
import { useState } from "react";

export function CourseFilterList({ courses }) {
  const [tier, setTier] = useState("all");
  const [query, setQuery] = useState("");

  const visibleCourses = courses.filter((course) => {
    const matchesTier =
      tier === "all" ||
      (tier === "free" && course.price === 0) ||
      (tier === "paid" && course.price > 0);
    const matchesQuery = course.title.toLowerCase().includes(query.toLowerCase());
    return matchesTier && matchesQuery;
  });

  return (
    <section>
      <input
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        placeholder="Search React courses..."
      />
      <div className="tabs">
        {["all", "free", "paid"].map((option) => (
          <button key={option} onClick={() => setTier(option)}>
            {option.toUpperCase()}
          </button>
        ))}
      </div>
      <ul>
        {visibleCourses.map((c) => (
          <li key={c.id}>
            {c.title} — {c.price === 0 ? "Free" : `$${c.price.toFixed(2)}`}
          </li>
        ))}
      </ul>
    </section>
  );
}
```"""
                },
                {
                    "title": "2. Custom Hooks & Abortable API Fetching",
                    "video_url": "https://www.youtube.com/watch?v=0ZJgIjIuY7U",
                    "content": """# Custom Hooks & Abortable API Fetching

Always cancel in-flight fetch requests inside `useEffect` cleanup using `AbortController` to prevent race conditions.

```jsx
import { useEffect, useState } from "react";

export function useFetchCourses(url) {
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const controller = new AbortController();
    setLoading(true);

    fetch(url, { signal: controller.signal })
      .then((res) => {
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        return res.json();
      })
      .then((json) => {
        setData(json.data || []);
        setError(null);
      })
      .catch((err) => {
        if (err.name !== "AbortError") setError(err.message);
      })
      .finally(() => setLoading(false));

    return () => controller.abort();
  }, [url]);

  return { data, loading, error };
}
```"""
                },
                {
                    "title": "3. Global State with Context API & Reducer",
                    "video_url": "https://www.youtube.com/watch?v=5LrDIWkK_Bc",
                    "content": """# Global State with Context API & `useReducer`

Combine `createContext` and `useReducer` to manage shopping cart or course checkout state cleanly across components.

```jsx
import { createContext, useContext, useReducer } from "react";

const CartContext = createContext(null);

function cartReducer(state, action) {
  switch (action.type) {
    case "ADD":
      if (state.some((item) => item.id === action.course.id)) return state;
      return [...state, action.course];
    case "REMOVE":
      return state.filter((item) => item.id !== action.id);
    case "CLEAR":
      return [];
    default:
      return state;
  }
}

export function CartProvider({ children }) {
  const [cart, dispatch] = useReducer(cartReducer, []);
  const total = cart.reduce((sum, item) => sum + item.price, 0);

  return (
    <CartContext.Provider value={{ cart, total, dispatch }}>
      {children}
    </CartContext.Provider>
  );
}

export const useCart = () => useContext(CartContext);
```"""
                }
            ],
            "quizzes": [
                {
                    "title": "React useEffect Cleanup & AbortController Quiz",
                    "question": "Why should a `useEffect` hook return `() => controller.abort()` when fetching data based on a changing `url` dependency?",
                    "option_a": "To force React to re-render twice",
                    "option_b": "To cancel stale in-flight requests on unmount or dependency change and avoid race conditions",
                    "option_c": "To clear localStorage automatically",
                    "option_d": "Because fetch() throws if AbortController is omitted",
                    "correct_option": "B",
                    "explanation": "Returning a cleanup function that aborts the previous `AbortController` prevents stale responses from overwriting newer state when props/URLs change rapidly."
                },
                {
                    "title": "React List Key Prop Quiz",
                    "question": "Why is using a stable unique `course.id` as the `key` prop preferred over the array index in `.map()`?",
                    "option_a": "Array indices are invalid JSX syntax",
                    "option_b": "Stable IDs allow React reconciliation to track item identity accurately when items are reordered or filtered",
                    "option_c": "IDs encrypt component props automatically",
                    "option_d": "Keys are passed as `this.props.key` inside child components",
                    "correct_option": "B",
                    "explanation": "Using stable IDs prevents React from mixing up component state or DOM nodes when list items are added, removed, or sorted."
                }
            ]
        },

        # 3. TypeScript (Paid)
        {
            "title": "TypeScript & Scalable Frontend Engineering",
            "category": "TypeScript",
            "level": "Intermediate",
            "price": 44.99,
            "instructor_email": "alex.rivera@learnhub.com",
            "description": "Write type-safe JavaScript applications using TypeScript interfaces, generics, discriminated unions, strict null checks, and typed REST API wrappers.",
            "lessons": [
                {
                    "title": "1. Interfaces, Type Aliases & Discriminated Unions",
                    "video_url": "https://www.youtube.com/watch?v=30LWjhZzg50",
                    "content": """# Interfaces & Discriminated Unions

Model Free and Paid courses at compile time so invalid states become impossible.

```typescript
type CourseAccess =
  | { kind: "free" }
  | { kind: "paid"; priceUsd: number; currency: "USD" };

interface Course {
  readonly id: number;
  title: string;
  level: "Beginner" | "Intermediate" | "Advanced";
  access: CourseAccess;
}

function formatCoursePrice(course: Course): string {
  switch (course.access.kind) {
    case "free":
      return "Free";
    case "paid":
      return `$${course.access.priceUsd.toFixed(2)}`;
  }
}

const tsCourse: Course = {
  id: 10,
  title: "TypeScript Engineering",
  level: "Intermediate",
  access: { kind: "paid", priceUsd: 44.99, currency: "USD" }
};

console.log(formatCoursePrice(tsCourse));
```"""
                },
                {
                    "title": "2. Generics & Typed API Response Helpers",
                    "video_url": "https://www.youtube.com/watch?v=nViEqpgwxHE",
                    "content": """# Generics & Typed API Wrappers

Generics let you reuse HTTP client utilities across any payload model with full IDE autocomplete.

```typescript
interface ApiResult<T> {
  ok: true;
  data: T;
}

interface ApiFailure {
  ok: false;
  error: string;
}

type ApiResponse<T> = ApiResult<T> | ApiFailure;

async function fetchJson<T>(url: string): Promise<ApiResponse<T>> {
  try {
    const res = await fetch(url);
    if (!res.ok) {
      return { ok: false, error: `Request failed with status ${res.status}` };
    }
    const data = (await res.json()) as T;
    return { ok: true, data };
  } catch (err) {
    return { ok: false, error: err instanceof Error ? err.message : "Unknown error" };
  }
}
```"""
                },
                {
                    "title": "3. Utility Types: Pick, Omit, Partial & Record",
                    "video_url": "https://www.youtube.com/watch?v=Tt9J9fP2i-o",
                    "content": """# Built-In TypeScript Utility Types

Derive DTOs (Data Transfer Objects) directly from core domain models without duplicating field declarations.

```typescript
interface UserAccount {
  id: number;
  name: string;
  email: string;
  role: "student" | "instructor" | "admin";
  passwordHash: string;
}

// Public profile omits sensitive fields
type PublicProfile = Omit<UserAccount, "passwordHash">;

// Patch payload makes selected fields optional
type UpdateProfileDto = Partial<Pick<UserAccount, "name" | "email">>;

// Lookup map keyed by role
const rolePermissions: Record<UserAccount["role"], string[]> = {
  student: ["enroll", "learn", "quiz"],
  instructor: ["create_course", "edit_lesson"],
  admin: ["approve_course", "manage_users"]
};
```"""
                }
            ],
            "quizzes": [
                {
                    "title": "TypeScript Discriminated Union Exhaustiveness Quiz",
                    "question": "In a discriminated union like `{ kind: 'free' } | { kind: 'paid'; priceUsd: number }`, what happens inside the `case 'paid':` branch of a `switch (access.kind)`?",
                    "option_a": "TypeScript narrows the type so `access.priceUsd` is safely accessible",
                    "option_b": "TypeScript widens the type to `any`",
                    "option_c": "A runtime type check is injected by TypeScript",
                    "option_d": "`priceUsd` remains undefined until cast with `as`",
                    "correct_option": "A",
                    "explanation": "Control-flow analysis narrows the union based on the literal `kind` discriminant, giving compile-time access to `priceUsd` only in the `paid` branch."
                },
                {
                    "title": "TypeScript Omit Utility Type Quiz",
                    "question": "What does `Omit<User, 'passwordHash'>` produce?",
                    "option_a": "A type containing only `passwordHash`",
                    "option_b": "A type containing all properties of `User` except `passwordHash`",
                    "option_c": "A runtime function that deletes `passwordHash` from objects",
                    "option_d": "An interface where `passwordHash` is optional",
                    "correct_option": "B",
                    "explanation": "`Omit<T, K>` constructs a new compile-time type with all properties from `T` except the keys specified in `K`."
                }
            ]
        },

        # 4. FastAPI (Paid)
        {
            "title": "FastAPI & High-Performance Python APIs",
            "category": "Backend",
            "level": "Intermediate",
            "price": 59.99,
            "instructor_email": "sarah.jenkins@learnhub.com",
            "description": "Design fast, self-documenting async REST APIs with FastAPI, Pydantic v2 validation, dependency injection, OpenAPI Swagger docs, and structured error handling.",
            "lessons": [
                {
                    "title": "1. Pydantic v2 Schemas & Automatic Request Validation",
                    "video_url": "https://www.youtube.com/watch?v=0sOvCWFmrtA",
                    "content": """# Pydantic v2 Schemas & Validation

FastAPI uses Python type hints and Pydantic models to validate request bodies and generate interactive OpenAPI docs automatically.

```python
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="LearnHub Course API", version="1.0.0")


class CourseCreate(BaseModel):
    title: str = Field(min_length=3, max_length=180)
    category: str = "Python"
    price: float = Field(ge=0.0, le=9999.99, default=0.0)


class CourseOut(CourseCreate):
    id: int
    is_free: bool


COURSES: list[CourseOut] = []


@app.post("/courses", response_model=CourseOut, status_code=status.HTTP_201_CREATED)
async def create_course(payload: CourseCreate):
    course = CourseOut(
        id=len(COURSES) + 1,
        is_free=(payload.price == 0.0),
        **payload.model_dump()
    )
    COURSES.append(course)
    return course
```"""
                },
                {
                    "title": "2. Dependency Injection & Role Authorization",
                    "video_url": "https://www.youtube.com/watch?v=7t2alSnE2-I",
                    "content": """# Dependency Injection with `Depends`

Extract authentication, database sessions, and role guards into reusable `Depends(...)` callables.

```python
from fastapi import Depends, FastAPI, Header, HTTPException, status

app = FastAPI()

FAKE_TOKENS = {
    "tok_student": {"email": "siva@example.com", "role": "student"},
    "tok_instructor": {"email": "sarah@learnhub.com", "role": "instructor"},
}


def get_current_user(x_token: str = Header(...)):
    user = FAKE_TOKENS.get(x_token)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API token"
        )
    return user


def require_instructor(user: dict = Depends(get_current_user)):
    if user["role"] not in ("instructor", "admin"):
        raise HTTPException(status_code=403, detail="Instructor role required")
    return user


@app.post("/instructor/courses")
def publish_new_course(user: dict = Depends(require_instructor)):
    return {"message": f"Authorized for {user['email']}"}
```"""
                },
                {
                    "title": "3. Async Concurrency & Background Tasks",
                    "video_url": "https://www.youtube.com/watch?v=tLKKmouUams",
                    "content": """# Async Endpoints & Background Tasks

Offload non-blocking work such as sending enrollment confirmation emails using `BackgroundTasks`.

```python
from fastapi import BackgroundTasks, FastAPI

app = FastAPI()


def send_receipt_email(email: str, course_title: str, txn_id: str):
    print(f"[EMAIL] Sent receipt {txn_id} to {email} for '{course_title}'")


@app.post("/checkout/{course_id}")
async def complete_checkout(
    course_id: int,
    student_email: str,
    background_tasks: BackgroundTasks
):
    txn_id = f"TXN-{course_id:04d}-OK"
    background_tasks.add_task(
        send_receipt_email,
        student_email,
        "FastAPI Mastery",
        txn_id
    )
    return {"status": "completed", "transaction_id": txn_id}
```"""
                }
            ],
            "quizzes": [
                {
                    "title": "FastAPI Pydantic Validation Quiz",
                    "question": "If a client sends `{\"title\": \"Hi\", \"price\": -10}` to an endpoint expecting `title: str = Field(min_length=3)` and `price: float = Field(ge=0.0)`, what HTTP status code does FastAPI automatically return?",
                    "option_a": "200 OK",
                    "option_b": "401 Unauthorized",
                    "option_c": "422 Unprocessable Entity",
                    "option_d": "500 Internal Server Error",
                    "correct_option": "C",
                    "explanation": "FastAPI automatically catches Pydantic `ValidationError` exceptions and responds with `422 Unprocessable Entity` containing field-level error details."
                },
                {
                    "title": "FastAPI Dependency Injection Quiz",
                    "question": "Which FastAPI utility is used to declare reusable request-scoped dependencies like database sessions or current-user auth checks?",
                    "option_a": "Depends()",
                    "option_b": "Inject()",
                    "option_c": "Middleware()",
                    "option_d": "BeforeRequest()",
                    "correct_option": "A",
                    "explanation": "`fastapi.Depends` declares dependencies that FastAPI resolves, injects, and cleans up per request."
                }
            ]
        },

        # 5. Django (Paid)
        {
            "title": "Django Full-Stack Web Applications",
            "category": "Backend",
            "level": "Intermediate",
            "price": 64.99,
            "instructor_email": "sarah.jenkins@learnhub.com",
            "description": "Build scalable web apps with Django's batteries-included architecture: ORM models, migrations, admin customization, class-based views, and Django REST Framework.",
            "lessons": [
                {
                    "title": "1. Django Models, ORM Queries & Migrations",
                    "video_url": "https://www.youtube.com/watch?v=F5mRW0jo-U4",
                    "content": """# Django Models & QuerySets

Define relational schemas in Python and query efficiently with `select_related` and `prefetch_related`.

```python
from django.db import models
from django.contrib.auth.models import User


class Course(models.Model):
    LEVEL_CHOICES = [
        ("Beginner", "Beginner"),
        ("Intermediate", "Intermediate"),
        ("Advanced", "Advanced"),
    ]
    title = models.CharField(max_length=180)
    price = models.DecimalField(max_digits=8, decimal_places=2, default=0.00)
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default="Beginner")
    instructor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="courses")
    published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def is_free(self) -> bool:
        return self.price <= 0

    def __str__(self) -> str:
        return f"{self.title} ({'Free' if self.is_free else f'${self.price}'})"
```"""
                },
                {
                    "title": "2. Class-Based Views & Django Forms",
                    "video_url": "https://www.youtube.com/watch?v=J3s2fT1Q2qQ",
                    "content": """# Class-Based Views & Access Mixins

Leverage `LoginRequiredMixin` and `ListView` / `CreateView` for clean, DRY server-rendered views.

```python
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView
from .models import Course


class CourseCatalogView(ListView):
    model = Course
    template_name = "courses/catalog.html"
    context_object_name = "courses"

    def get_queryset(self):
        qs = Course.objects.filter(published=True).select_related("instructor")
        tier = self.request.GET.get("pricing")
        if tier == "free":
            return qs.filter(price=0)
        if tier == "paid":
            return qs.filter(price__gt=0)
        return qs


class CourseCreateView(LoginRequiredMixin, CreateView):
    model = Course
    fields = ["title", "level", "price", "published"]
    success_url = reverse_lazy("catalog")

    def form_valid(self, form):
        form.instance.instructor = self.request.user
        return super().form_valid(form)
```"""
                },
                {
                    "title": "3. Django REST Framework Serializers & ViewSets",
                    "video_url": "https://www.youtube.com/watch?v=cJveiktaOSQ",
                    "content": """# Django REST Framework (DRF)

Expose JSON APIs in minutes using `ModelSerializer` and `ModelViewSet`.

```python
from rest_framework import serializers, viewsets, permissions
from .models import Course


class CourseSerializer(serializers.ModelSerializer):
    instructor_name = serializers.ReadOnlyField(source="instructor.username")
    is_free = serializers.ReadOnlyField()

    class Meta:
        model = Course
        fields = ["id", "title", "level", "price", "is_free", "instructor_name"]


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.filter(published=True)
    serializer_class = CourseSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(instructor=self.request.user)
```"""
                }
            ],
            "quizzes": [
                {
                    "title": "Django N+1 Query Prevention Quiz",
                    "question": "Which QuerySet method performs an SQL JOIN to fetch a related `ForeignKey` object (`instructor`) in the same query, avoiding N+1 queries?",
                    "option_a": "Course.objects.select_related('instructor')",
                    "option_b": "Course.objects.defer('instructor')",
                    "option_c": "Course.objects.only('instructor')",
                    "option_d": "Course.objects.values_list('instructor')",
                    "correct_option": "A",
                    "explanation": "`select_related` follows single-valued `ForeignKey` / `OneToOneField` relationships via SQL JOINs so accessing `course.instructor` triggers zero extra queries."
                },
                {
                    "title": "Django Migrations Workflow Quiz",
                    "question": "After adding a new `price` field to a Django model, which two commands generate and apply the database schema change?",
                    "option_a": "django startapp & django runserver",
                    "option_b": "python manage.py makemigrations & python manage.py migrate",
                    "option_c": "python manage.py syncdb & python manage.py flush",
                    "option_d": "python manage.py collectstatic & python manage.py check",
                    "correct_option": "B",
                    "explanation": "`makemigrations` creates the migration file describing model changes, and `migrate` applies those SQL changes to the database."
                }
            ]
        },

        # 6. Node.js & Express (Paid)
        {
            "title": "Node.js & Express REST API Engineering",
            "category": "Backend",
            "level": "Intermediate",
            "price": 49.99,
            "instructor_email": "alex.rivera@learnhub.com",
            "description": "Build modular Node.js backend services with Express routers, custom middleware, JWT authentication, centralized error handling, and async controllers.",
            "lessons": [
                {
                    "title": "1. Express Application Structure & Middleware Pipeline",
                    "video_url": "https://www.youtube.com/watch?v=SccSCuHhOw0",
                    "content": """# Express Middleware & Modular Routers

Middleware functions intercept requests for logging, JSON parsing, authentication, and error handling.

```javascript
import express from "express";

const app = express();
app.use(express.json());

// Request timing middleware
app.use((req, res, next) => {
  const started = Date.now();
  res.on("finish", () => {
    const ms = Date.now() - started;
    console.log(`${req.method} ${req.originalUrl} -> ${res.statusCode} (${ms}ms)`);
  });
  next();
});

const courses = [
  { id: 1, title: "Node.js APIs", price: 49.99 },
  { id: 2, title: "Git Essentials", price: 0 }
];

app.get("/api/courses", (req, res) => {
  const { pricing } = req.query;
  const filtered = courses.filter((c) => {
    if (pricing === "free") return c.price === 0;
    if (pricing === "paid") return c.price > 0;
    return true;
  });
  res.json({ count: filtered.length, data: filtered });
});
```"""
                },
                {
                    "title": "2. JWT Authentication & Protected Routes",
                    "video_url": "https://www.youtube.com/watch?v=mbsmsi7l3r4",
                    "content": """# JWT Authentication & Route Guards

Verify Bearer tokens in middleware and attach the decoded user payload to `req.user`.

```javascript
import jwt from "jsonwebtoken";

const JWT_SECRET = process.env.JWT_SECRET || "dev-secret-change-in-prod";

export function issueToken(user) {
  return jwt.sign(
    { sub: user.id, role: user.role },
    JWT_SECRET,
    { expiresIn: "2h" }
  );
}

export function requireAuth(req, res, next) {
  const header = req.headers.authorization || "";
  const token = header.startsWith("Bearer ") ? header.slice(7) : null;
  if (!token) {
    return res.status(401).json({ error: "Missing Bearer token" });
  }
  try {
    req.user = jwt.verify(token, JWT_SECRET);
    next();
  } catch {
    return res.status(401).json({ error: "Invalid or expired token" });
  }
}
```"""
                },
                {
                    "title": "3. Centralized Async Error Handling",
                    "video_url": "https://www.youtube.com/watch?v=DyqVqaf1ACS",
                    "content": """# Centralized Error Middleware

Use an `AppError` class and an Express 4-argument error handler `(err, req, res, next)` so every endpoint returns consistent JSON errors.

```javascript
class AppError extends Error {
  constructor(message, statusCode = 400) {
    super(message);
    this.statusCode = statusCode;
  }
}

const asyncHandler = (fn) => (req, res, next) =>
  Promise.resolve(fn(req, res, next)).catch(next);

// Example route throwing a domain error
app.get(
  "/api/courses/:id",
  asyncHandler(async (req, res) => {
    const course = await findCourseById(Number(req.params.id));
    if (!course) throw new AppError("Course not found", 404);
    res.json({ data: course });
  })
);

// Global error middleware (must have 4 parameters)
app.use((err, req, res, _next) => {
  const status = err.statusCode || 500;
  res.status(status).json({
    error: err.message || "Internal Server Error"
  });
});
```"""
                }
            ],
            "quizzes": [
                {
                    "title": "Express Error Middleware Signature Quiz",
                    "question": "How does Express recognize a middleware function as an error-handling middleware rather than a normal middleware?",
                    "option_a": "It is named `errorHandler`",
                    "option_b": "It accepts exactly 4 parameters: `(err, req, res, next)`",
                    "option_c": "It uses `app.error()` instead of `app.use()`",
                    "option_d": "It returns a Promise rejection",
                    "correct_option": "B",
                    "explanation": "Express inspects function `.length` (arity) and routes `next(err)` calls exclusively to middleware functions defined with 4 parameters `(err, req, res, next)`."
                },
                {
                    "title": "JWT Authorization Header Format Quiz",
                    "question": "What is the standard HTTP header format for sending a JSON Web Token to a REST API?",
                    "option_a": "`Authentication: JWT <token>`",
                    "option_b": "`Authorization: Bearer <token>`",
                    "option_c": "`X-Password: <token>`",
                    "option_d": "`Cookie-Token: <token>`",
                    "correct_option": "B",
                    "explanation": "RFC 6750 defines the `Authorization: Bearer <token>` header scheme for bearer token authentication."
                }
            ]
        },

        # 7. Machine Learning with Scikit-Learn (Paid)
        {
            "title": "Machine Learning Foundations with Scikit-Learn",
            "category": "AI & ML",
            "level": "Intermediate",
            "price": 69.99,
            "instructor_email": "maya.patel@learnhub.com",
            "description": "Train, validate, and deploy supervised machine learning models using Scikit-Learn pipelines, feature scaling, cross-validation, and classification/regression metrics.",
            "lessons": [
                {
                    "title": "1. Train/Test Splits & Linear Regression",
                    "video_url": "https://www.youtube.com/watch?v=pqNCD_5r0IU",
                    "content": """# Supervised Regression & Data Splitting

Always split data before fitting scalers or models to prevent data leakage.

```python
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Hours studied -> expected exam score
X = np.array([[2], [4], [6], [8], [10], [12], [14], [16]])
y = np.array([52, 60, 68, 75, 81, 88, 92, 97])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)
preds = model.predict(X_test)

print("Predictions:", np.round(preds, 2))
print("MAE:", round(mean_absolute_error(y_test, preds), 2))
print("R^2:", round(r2_score(y_test, preds), 3))
```"""
                },
                {
                    "title": "2. Scikit-Learn Pipelines & ColumnTransformer",
                    "video_url": "https://www.youtube.com/watch?v=irHhDMbw3xo",
                    "content": """# Leak-Free Preprocessing with Pipelines

`Pipeline` bundles imputation, scaling, one-hot encoding, and model training into a single reproducible estimator.

```python
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier

df = pd.DataFrame({
    "hours_studied": [1.5, 8.0, 3.0, 10.0, None, 6.5],
    "track": ["Python", "ML", "Web", "ML", "Python", "Web"],
    "passed": [0, 1, 0, 1, 0, 1]
})

X = df[["hours_studied", "track"]]
y = df["passed"]

preprocessor = ColumnTransformer([
    ("num", Pipeline([
        ("impute", SimpleImputer(strategy="median")),
        ("scale", StandardScaler())
    ]), ["hours_studied"]),
    ("cat", OneHotEncoder(handle_unknown="ignore"), ["track"])
])

clf = Pipeline([
    ("prep", preprocessor),
    ("model", RandomForestClassifier(n_estimators=100, random_state=42))
])

clf.fit(X, y)
print("Sample prediction:", clf.predict(pd.DataFrame({"hours_studied": [7.5], "track": ["ML"]})))
```"""
                },
                {
                    "title": "3. Cross-Validation & Classification Metrics",
                    "video_url": "https://www.youtube.com/watch?v=fSytzGwwBVw",
                    "content": """# K-Fold Cross-Validation & Precision/Recall

For imbalanced datasets, accuracy alone is misleading—evaluate **Precision**, **Recall**, and **F1-score**.

```python
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.metrics import classification_report

X, y = make_classification(
    n_samples=300, n_features=6, weights=[0.8, 0.2], random_state=42
)

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
clf = LogisticRegression()

f1_scores = cross_val_score(clf, X, y, cv=cv, scoring="f1")
print("5-Fold F1 scores:", f1_scores.round(3))
print("Mean F1:", round(f1_scores.mean(), 3))
```"""
                }
            ],
            "quizzes": [
                {
                    "title": "Preventing ML Data Leakage Quiz",
                    "question": "Why should `StandardScaler().fit()` only be called on `X_train` (or inside a `Pipeline` during cross-validation) rather than on the full dataset before splitting?",
                    "option_a": "StandardScaler throws an error on large datasets",
                    "option_b": "Fitting on the full dataset leaks test-set mean/variance into training, inflating validation metrics",
                    "option_c": "Test data does not need scaling",
                    "option_d": "Scikit-Learn requires `fit()` on test data first",
                    "correct_option": "B",
                    "explanation": "Computing scaling statistics across the test set leaks future/unseen distribution info into the model training phase."
                },
                {
                    "title": "Imbalanced Classification Metric Quiz",
                    "question": "If 98% of transactions are legitimate and only 2% are fraud, why is raw Accuracy a poor metric?",
                    "option_a": "A trivial model predicting 'not fraud' every time achieves 98% accuracy while catching 0% of fraud",
                    "option_b": "Accuracy cannot be computed for binary labels",
                    "option_c": "Accuracy ignores true negatives",
                    "option_d": "Accuracy requires regression targets",
                    "correct_option": "A",
                    "explanation": "On imbalanced classes, Precision, Recall, F1-score, or PR-AUC measure minority-class performance far better than raw accuracy."
                }
            ]
        },

        # 8. Deep Learning with PyTorch (Paid)
        {
            "title": "Deep Learning & Neural Networks with PyTorch",
            "category": "AI & ML",
            "level": "Advanced",
            "price": 89.99,
            "instructor_email": "maya.patel@learnhub.com",
            "description": "Master PyTorch tensors, automatic differentiation (autograd), custom `nn.Module` architectures, GPU-ready DataLoaders, and clean training/validation loops.",
            "lessons": [
                {
                    "title": "1. PyTorch Tensors & Automatic Differentiation (Autograd)",
                    "video_url": "https://www.youtube.com/watch?v=GIsg-ZUy0MY",
                    "content": """# Tensors & Autograd

PyTorch dynamically builds a computation graph whenever `requires_grad=True`, allowing `.backward()` to compute exact gradients.

```python
import torch

# Learnable parameters
w = torch.tensor([2.5], requires_grad=True)
b = torch.tensor([0.5], requires_grad=True)

x = torch.tensor([4.0])
y_true = torch.tensor([12.0])

# Forward pass
y_pred = w * x + b
loss = (y_pred - y_true) ** 2

# Backward pass computes d(loss)/dw and d(loss)/db
loss.backward()

print(f"Loss: {loss.item():.2f}")
print(f"Gradient dw: {w.grad.item():.2f}, db: {b.grad.item():.2f}")
```"""
                },
                {
                    "title": "2. Building Neural Networks with `nn.Module`",
                    "video_url": "https://www.youtube.com/watch?v=Jy4wM2X21u0",
                    "content": """# Custom `nn.Module` Architectures

Subclass `torch.nn.Module` to compose layers, activations, and dropout into reusable neural network models.

```python
import torch
import torch.nn as nn


class CourseSuccessNet(nn.Module):
    def __init__(self, in_features: int):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(in_features, 32),
            nn.ReLU(),
            nn.Dropout(0.2),
            nn.Linear(32, 16),
            nn.ReLU(),
            nn.Linear(16, 1)
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x)


model = CourseSuccessNet(in_features=4)
sample_batch = torch.randn(8, 4)
logits = model(sample_batch)
print("Output shape:", logits.shape)  # (8, 1)
```"""
                },
                {
                    "title": "3. The PyTorch Training & Evaluation Loop",
                    "video_url": "https://www.youtube.com/watch?v=V_xro1bcAuA",
                    "content": """# Training & Evaluation Loop

Remember the golden sequence: `optimizer.zero_grad()`, `loss.backward()`, `optimizer.step()`, and `torch.no_grad()` during evaluation.

```python
import torch
import torch.nn as nn

model = nn.Sequential(nn.Linear(4, 16), nn.ReLU(), nn.Linear(16, 2))
criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3)

X_batch = torch.randn(16, 4)
y_batch = torch.randint(0, 2, (16,))

# Training step
model.train()
optimizer.zero_grad()
outputs = model(X_batch)
loss = criterion(outputs, y_batch)
loss.backward()
optimizer.step()

# Evaluation step
model.eval()
with torch.no_grad():
    val_preds = model(X_batch).argmax(dim=1)
    acc = (val_preds == y_batch).float().mean().item()
    print(f"Loss: {loss.item():.4f} | Batch Acc: {acc:.2%}")
```"""
                }
            ],
            "quizzes": [
                {
                    "title": "PyTorch Zero Gradients Quiz",
                    "question": "Why must `optimizer.zero_grad()` be called on every training iteration in PyTorch?",
                    "option_a": "To reset model weights back to zero",
                    "option_b": "Because PyTorch accumulates `.grad` values across `.backward()` calls by default",
                    "option_c": "To free GPU memory",
                    "option_d": "To disable dropout layers",
                    "correct_option": "B",
                    "explanation": "PyTorch adds newly computed gradients to existing `.grad` buffers. Calling `zero_grad()` clears previous-step gradients before the next backward pass."
                },
                {
                    "title": "PyTorch Eval Mode & No Grad Quiz",
                    "question": "What does `model.eval()` combined with `with torch.no_grad():` do during validation?",
                    "option_a": "Freezes learning rate to 0.01",
                    "option_b": "Sets Dropout/BatchNorm to inference behavior and skips storing autograd computation graphs",
                    "option_c": "Converts tensors from float32 to int64",
                    "option_d": "Automatically saves checkpoints to disk",
                    "correct_option": "B",
                    "explanation": "`model.eval()` disables dropout randomness and uses running BatchNorm stats, while `torch.no_grad()` saves memory and compute by disabling gradient tracking."
                }
            ]
        },

        # 9. Generative AI & LLM Engineering (Paid)
        {
            "title": "Generative AI & LLM App Engineering with Python",
            "category": "AI & ML",
            "level": "Advanced",
            "price": 79.99,
            "instructor_email": "maya.patel@learnhub.com",
            "description": "Engineer production AI applications: structured JSON extraction, embeddings & Retrieval-Augmented Generation (RAG), chunking strategies, and tool-calling agents.",
            "lessons": [
                {
                    "title": "1. Document Chunking & Vector Cosine Similarity",
                    "video_url": "https://www.youtube.com/watch?v=T-D1OfcDW1M",
                    "content": """# Text Chunking & Cosine Similarity for RAG

Before querying an LLM with private knowledge, split documents into overlapping chunks and rank relevance using cosine similarity.

```python
import math


def chunk_text(text: str, chunk_size: int = 200, overlap: int = 40) -> list[str]:
    words = text.split()
    chunks = []
    step = max(1, chunk_size - overlap)
    for start in range(0, len(words), step):
        chunk = " ".join(words[start:start + chunk_size])
        if chunk:
            chunks.append(chunk)
    return chunks


def cosine_similarity(vec_a: list[float], vec_b: list[float]) -> float:
    dot = sum(a * b for a, b in zip(vec_a, vec_b))
    norm_a = math.sqrt(sum(a * a for a in vec_a))
    norm_b = math.sqrt(sum(b * b for b in vec_b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


print("Similarity:", round(cosine_similarity([0.8, 0.2, 0.5], [0.7, 0.3, 0.5]), 4))
```"""
                },
                {
                    "title": "2. Structured Outputs & Prompt Grounding",
                    "video_url": "https://www.youtube.com/watch?v=jC4v5AS4RIM",
                    "content": """# Structured Outputs & Grounded Prompts

Constrain LLM responses with explicit schemas and validate output with Pydantic before storing or rendering.

```python
from pydantic import BaseModel, Field


class QuizDraft(BaseModel):
    question: str
    options: list[str] = Field(min_length=4, max_length=4)
    correct_index: int = Field(ge=0, le=3)
    explanation: str


def build_rag_prompt(context_chunks: list[str], user_question: str) -> str:
    joined_context = "\\n---\\n".join(context_chunks)
    return (
        "Answer ONLY using the verified context below. "
        "If the answer is absent, say 'Not covered in context.'\\n\\n"
        f"CONTEXT:\\n{joined_context}\\n\\n"
        f"QUESTION: {user_question}"
    )


raw_llm_json = '''{
  "question": "What does RAG stand for?",
  "options": ["Random Access Graph", "Retrieval-Augmented Generation", "Rapid AI Gateway", "Recursive Agent Graph"],
  "correct_index": 1,
  "explanation": "RAG retrieves relevant context chunks and injects them into the prompt."
}'''

validated = QuizDraft.model_validate_json(raw_llm_json)
print("Validated Question:", validated.question)
```"""
                },
                {
                    "title": "3. Tool-Calling Agent Dispatch Loop",
                    "video_url": "https://www.youtube.com/watch?v=F8NKVhkZZWI",
                    "content": """# Safe Tool-Calling Agent Loop

Allow an LLM to request registered Python functions by name, validate arguments, and bound maximum iterations.

```python
import json


def lookup_course_price(course_name: str) -> dict:
    catalog = {
        "python masterclass": {"price": 0.0, "tier": "Free"},
        "flask web dev": {"price": 49.99, "tier": "Paid"},
    }
    return catalog.get(course_name.lower(), {"error": "Course not found"})


TOOLS = {"lookup_course_price": lookup_course_price}


def execute_tool_call(tool_name: str, args_json: str) -> str:
    if tool_name not in TOOLS:
        return json.dumps({"error": f"Unknown tool: {tool_name}"})
    args = json.loads(args_json)
    result = TOOLS[tool_name](**args)
    return json.dumps(result)


print(execute_tool_call("lookup_course_price", '{"course_name": "Flask Web Dev"}'))
```"""
                }
            ],
            "quizzes": [
                {
                    "title": "RAG Chunk Overlap Purpose Quiz",
                    "question": "Why do RAG pipelines typically include a token/word overlap between consecutive document chunks?",
                    "option_a": "To double database storage fees",
                    "option_b": "To preserve context across chunk boundaries so sentences split at the edge aren't orphaned",
                    "option_c": "To encrypt vector embeddings",
                    "option_d": "To bypass model context limits",
                    "correct_option": "B",
                    "explanation": "Overlapping chunks ensure ideas spanning a boundary appear intact in at least one chunk for accurate semantic retrieval."
                },
                {
                    "title": "LLM Tool Execution Safety Quiz",
                    "question": "When an LLM emits a tool call, how should the backend execute it?",
                    "option_a": "Pass the string straight to `eval()`",
                    "option_b": "Look up the tool name in an explicit allowlist dictionary and validate parsed arguments",
                    "option_c": "Run arbitrary shell commands from the prompt",
                    "option_d": "Trust every argument without type checking",
                    "correct_option": "B",
                    "explanation": "Allowlisting registered functions and validating arguments prevents prompt injection from invoking unintended operations."
                }
            ]
        },

        # 10. Docker & CI/CD (Free)
        {
            "title": "Docker, Containers & CI/CD DevOps Pipelines",
            "category": "DevOps",
            "level": "Intermediate",
            "price": 0.0,
            "instructor_email": "alex.rivera@learnhub.com",
            "description": "Package Python and web applications in lean Docker containers, orchestrate multi-service stacks with Docker Compose, and automate testing with GitHub Actions.",
            "lessons": [
                {
                    "title": "1. Production Multi-Stage Dockerfiles for Python",
                    "video_url": "https://www.youtube.com/watch?v=3c-iBn73dDE",
                    "content": """# Production Dockerfiles for Python Web Apps

Use slim base images, layer caching for `requirements.txt`, and a non-root user for container security.

```dockerfile
# syntax=docker/dockerfile:1
FROM python:3.11-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install dependencies before copying source for optimal layer caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Create non-root user
RUN useradd --create-home appuser
COPY . .
RUN chown -R appuser:appuser /app
USER appuser

EXPOSE 5000
CMD ["python", "app.py"]
```"""
                },
                {
                    "title": "2. Multi-Container Stacks with Docker Compose",
                    "video_url": "https://www.youtube.com/watch?v=DM65_JyGxCo",
                    "content": """# Docker Compose: Web App + PostgreSQL

Run your application alongside a database with health checks and persistent named volumes.

```yaml
services:
  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_USER: learnhub
      POSTGRES_PASSWORD: secret_dev_password
      POSTGRES_DB: learnhub_db
    volumes:
      - pg_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U learnhub"]
      interval: 5s
      timeout: 3s
      retries: 5

  web:
    build: .
    ports:
      - "5000:5000"
    environment:
      DATABASE_URL: postgresql://learnhub:secret_dev_password@db:5432/learnhub_db
    depends_on:
      db:
        condition: service_healthy

volumes:
  pg_data:
```"""
                },
                {
                    "title": "3. Automated CI Pipelines with GitHub Actions",
                    "video_url": "https://www.youtube.com/watch?v=R8_veQiYBjI",
                    "content": """# GitHub Actions CI Workflow

Automatically install dependencies, run tests, and build Docker images on every push or pull request.

```yaml
name: CI Pipeline

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
          cache: "pip"
      - run: pip install -r requirements.txt pytest
      - run: pytest -v
```"""
                }
            ],
            "quizzes": [
                {
                    "title": "Dockerfile Layer Caching Quiz",
                    "question": "Why should `COPY requirements.txt .` and `RUN pip install ...` appear BEFORE `COPY . .` in a Dockerfile?",
                    "option_a": "Docker forbids copying directories before files",
                    "option_b": "So Docker reuses the cached dependency layer whenever source code changes without changing `requirements.txt`",
                    "option_c": "Because `pip install` deletes application source files",
                    "option_d": "To make the image larger",
                    "correct_option": "B",
                    "explanation": "Docker invalidates cache for a layer and all subsequent layers when copied files change. Copying `requirements.txt` first avoids re-installing packages on every code edit."
                },
                {
                    "title": "Docker Compose Named Volumes Quiz",
                    "question": "What is the purpose of declaring `pg_data:/var/lib/postgresql/data` in a Docker Compose file?",
                    "option_a": "To expose database logs in the browser",
                    "option_b": "To persist database files across container restarts and recreations",
                    "option_c": "To copy Python dependencies into Postgres",
                    "option_d": "To encrypt SQL queries",
                    "correct_option": "B",
                    "explanation": "Container filesystems are ephemeral; a named volume stores database state outside the container lifecycle."
                }
            ]
        },

        # 11. Git & GitHub (Free)
        {
            "title": "Git, GitHub & Collaborative Engineering Workflows",
            "category": "DevOps",
            "level": "Beginner",
            "price": 0.0,
            "instructor_email": "alex.rivera@learnhub.com",
            "description": "Master Git version control from daily commits and feature branches to rebasing, resolving merge conflicts, stashing, and clean Pull Request workflows.",
            "lessons": [
                {
                    "title": "1. Core Git Workflow: Staging, Branching & Committing",
                    "video_url": "https://www.youtube.com/watch?v=RGOj5yH7evk",
                    "content": """# Core Git Workflow & Feature Branching

Keep `main` deployable by developing every feature or fix on an isolated branch.

```bash
# Check repository status and branch history
git status
git log --oneline --graph --decorate -n 10

# Create and switch to a new feature branch
git switch -c feat/paid-course-checkout

# Stage specific files and write an atomic commit
git add app.py templates/checkout.html
git commit -m "feat: add checkout flow for paid courses"

# Push branch and set upstream tracking
git push -u origin feat/paid-course-checkout
```"""
                },
                {
                    "title": "2. Syncing with Main, Rebasing & Resolving Conflicts",
                    "video_url": "https://www.youtube.com/watch?v=CRlGDDprd78",
                    "content": """# Rebasing & Safe Conflict Resolution

Update your feature branch cleanly against `origin/main` before opening a Pull Request.

```bash
# Fetch latest remote commits without altering working tree
git fetch origin

# Replay local feature commits on top of updated main
git rebase origin/main

# If a conflict occurs:
# 1. Edit conflicted markers (<<<<<<<, =======, >>>>>>>)
# 2. Stage resolved files and continue
git add app.py
git rebase --continue

# Or abort safely at any time:
# git rebase --abort
```"""
                },
                {
                    "title": "3. Stashing, Reflog Recovery & Tagging Releases",
                    "video_url": "https://www.youtube.com/watch?v=Uszj_k0DGsg",
                    "content": """# Stashing, Recovery & Semantic Tags

Use `git stash` to pause work without committing unfinished code, and `git reflog` to recover from accidental resets.

```bash
# Temporarily save uncommitted changes with a label
git stash push -m "wip: checkout styling"
git stash list
git stash pop

# Inspect recent HEAD movements (safety net for recovery)
git reflog -n 10

# Create an annotated semantic release tag
git tag -a v1.2.0 -m "Release v1.2.0: Free & Paid Courses"
git push origin v1.2.0
```"""
                }
            ],
            "quizzes": [
                {
                    "title": "Git Fetch vs Pull Quiz",
                    "question": "How does `git fetch origin` differ from `git pull origin main`?",
                    "option_a": "`git fetch` downloads remote metadata/commits without merging into your current branch",
                    "option_b": "`git fetch` deletes local untracked files",
                    "option_c": "`git pull` only works on tags",
                    "option_d": "They are identical aliases",
                    "correct_option": "A",
                    "explanation": "`git fetch` updates remote-tracking branches (`origin/main`) safely without modifying your checked-out working branch, whereas `git pull` fetches and immediately merges/rebases."
                },
                {
                    "title": "Git Stash Usage Quiz",
                    "question": "Which command saves your uncommitted working directory changes onto a stack and restores a clean working tree?",
                    "option_a": "`git clean -fd`",
                    "option_b": "`git stash push`",
                    "option_c": "`git reset --hard`",
                    "option_d": "`git cherry-pick`",
                    "correct_option": "B",
                    "explanation": "`git stash push` saves dirty changes so you can switch branches or pull updates and later re-apply them with `git stash pop`."
                }
            ]
        },

        # 12. Automated Testing with Pytest (Free)
        {
            "title": "Automated Software Testing with Pytest & Mocking",
            "category": "Testing",
            "level": "Intermediate",
            "price": 0.0,
            "instructor_email": "sarah.jenkins@learnhub.com",
            "description": "Write reliable unit and integration tests in Python with Pytest fixtures, `@pytest.mark.parametrize`, Flask test clients, and `monkeypatch` / `unittest.mock`.",
            "lessons": [
                {
                    "title": "1. Fixtures & Parametrized Edge-Case Testing",
                    "video_url": "https://www.youtube.com/watch?v=cHYq1MRoyI0",
                    "content": """# Pytest Fixtures & Parametrization

Eliminate repetitive setup with `@pytest.fixture` and test multiple inputs cleanly via `@pytest.mark.parametrize`.

```python
import pytest


def calculate_final_price(price: float, discount_pct: float = 0.0) -> float:
    if price < 0 or not (0 <= discount_pct <= 100):
        raise ValueError("Invalid price or discount")
    return round(price * (1 - discount_pct / 100), 2)


@pytest.mark.parametrize(
    "price,discount,expected",
    [
        (0.0, 0, 0.0),
        (50.0, 20, 40.0),
        (49.99, 10, 44.99),
        (100.0, 100, 0.0),
    ]
)
def test_calculate_final_price(price, discount, expected):
    assert calculate_final_price(price, discount) == expected


def test_invalid_negative_price():
    with pytest.raises(ValueError):
        calculate_final_price(-5.0)
```"""
                },
                {
                    "title": "2. Testing Flask Routes with Test Client Fixtures",
                    "video_url": "https://www.youtube.com/watch?v=RLKWvwYZ2-I",
                    "content": """# Integration Testing Flask Routes

Configure an isolated temporary SQLite database per test session so tests never mutate production data.

```python
import pytest
from app import app, db, Course, User


@pytest.fixture
def client(tmp_path):
    db_file = tmp_path / "test.db"
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_file}"

    with app.app_context():
        db.create_all()
        yield app.test_client()
        db.session.remove()
        db.drop_all()


def test_catalog_loads(client):
    res = client.get("/")
    assert res.status_code == 200
    assert b"Explore Courses" in res.data
```"""
                },
                {
                    "title": "3. Isolating External Services with Monkeypatch & Mock",
                    "video_url": "https://www.youtube.com/watch?v=1Lfv5tUGsn8",
                    "content": """# Mocking External Payment Gateways

Never hit real payment processors or email APIs during unit tests—replace them with deterministic doubles.

```python
from unittest.mock import Mock


def process_gateway_charge(gateway, amount: float) -> str:
    if amount <= 0:
        return "FREE_ENROLL"
    receipt = gateway.charge(amount=amount, currency="USD")
    if not receipt.get("approved"):
        raise RuntimeError("Payment declined")
    return receipt["txn_id"]


def test_paid_charge_uses_gateway():
    fake_gateway = Mock()
    fake_gateway.charge.return_value = {"approved": True, "txn_id": "TXN-991"}

    result = process_gateway_charge(fake_gateway, 49.99)
    assert result == "TXN-991"
    fake_gateway.charge.assert_called_once_with(amount=49.99, currency="USD")
```"""
                }
            ],
            "quizzes": [
                {
                    "title": "Pytest Parametrize Purpose Quiz",
                    "question": "What is the main benefit of `@pytest.mark.parametrize`?",
                    "option_a": "It skips failing assertions automatically",
                    "option_b": "It runs the same test function across multiple input/expected pairs, reporting each case separately",
                    "option_c": "It compiles Python into C extensions",
                    "option_d": "It runs tests in random database tables",
                    "correct_option": "B",
                    "explanation": "`@pytest.mark.parametrize` lets you cover many input combinations cleanly without duplicating test functions."
                },
                {
                    "title": "Pytest Exception Assertion Quiz",
                    "question": "How do you assert in Pytest that calling `fn()` raises a `ValueError`?",
                    "option_a": "`assert raises(fn(), ValueError)`",
                    "option_b": "`with pytest.raises(ValueError): fn()`",
                    "option_c": "`try: fn() except ValueError: assert False`",
                    "option_d": "`pytest.expect(fn).to_throw()`",
                    "correct_option": "B",
                    "explanation": "The `with pytest.raises(ValueError):` context manager passes only if `ValueError` is raised inside its block."
                }
            ]
        },

        # 13. Cybersecurity (Paid)
        {
            "title": "Web Application Security & Ethical Hacking Essentials",
            "category": "Cybersecurity",
            "level": "Intermediate",
            "price": 59.99,
            "instructor_email": "sarah.jenkins@learnhub.com",
            "description": "Defend web applications against OWASP Top 10 vulnerabilities: SQL injection, XSS, broken access control (IDOR), password hashing, and secure HTTP headers.",
            "lessons": [
                {
                    "title": "1. Preventing SQL Injection with Parameterized Queries",
                    "video_url": "https://www.youtube.com/watch?v=ciNHn38EyRc",
                    "content": """# Parameterized Queries vs SQL Injection

Never interpolate user input into SQL strings. Always bind parameters or use an ORM.

```python
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, email TEXT, role TEXT)")
conn.execute("INSERT INTO users (email, role) VALUES (?, ?)", ("alice@example.com", "student"))

# VULNERABLE (Do NOT do this):
# query = f"SELECT * FROM users WHERE email = '{user_input}'"

# SECURE: Bound placeholder (?) treats attacker payload strictly as literal data
attacker_input = "' OR '1'='1"
rows = conn.execute(
    "SELECT id, email, role FROM users WHERE email = ?",
    (attacker_input,)
).fetchall()

print("Secure query result count:", len(rows))  # 0
```"""
                },
                {
                    "title": "2. Cross-Site Scripting (XSS) & Output Escaping",
                    "video_url": "https://www.youtube.com/watch?v=EoaDgUgS6QA",
                    "content": """# Defending Against XSS

Always escape untrusted HTML before rendering into the DOM (`textContent` instead of `innerHTML` for plain text) and set strict Content-Security-Policy headers.

```javascript
// Safe DOM text insertion prevents script execution
function renderCommentSafely(container, username, message) {
  const card = document.createElement("div");
  const authorEl = document.createElement("strong");
  const bodyEl = document.createElement("p");

  // textContent neutralizes <script> or <img onerror=...> payloads
  authorEl.textContent = username;
  bodyEl.textContent = message;

  card.append(authorEl, bodyEl);
  container.appendChild(card);
}
```"""
                },
                {
                    "title": "3. Secure Password Hashing & Access Control Checks",
                    "video_url": "https://www.youtube.com/watch?v=8ZtInClXe1Q",
                    "content": """# Password Hashing & Ownership Verification

Use salted adaptive password hashing (PBKDF2/Argon2/bcrypt) and verify resource ownership on every mutating route to prevent IDOR attacks.

```python
from werkzeug.security import generate_password_hash, check_password_hash

# Salted PBKDF2 hash
hashed = generate_password_hash("StrongPass!2026")
print("Stored hash prefix:", hashed[:20])
print("Valid login check:", check_password_hash(hashed, "StrongPass!2026"))
print("Wrong password check:", check_password_hash(hashed, "guess123"))


def can_edit_course(current_user_id: int, current_role: str, course_owner_id: int) -> bool:
    return current_role == "admin" or current_user_id == course_owner_id


print("Non-owner instructor allowed?", can_edit_course(99, "instructor", 4))  # False
```"""
                }
            ],
            "quizzes": [
                {
                    "title": "SQL Injection Prevention Quiz",
                    "question": "Which coding practice fundamentally eliminates SQL Injection vulnerabilities?",
                    "option_a": "Stripping the word `SELECT` with `.replace()`",
                    "option_b": "Using parameterized queries / prepared statements (or ORM bindings)",
                    "option_c": "Hiding SQL errors from HTML templates only",
                    "option_d": "Base64-encoding the SQL query string",
                    "correct_option": "B",
                    "explanation": "Parameterized queries separate SQL structure from data values at the database driver level so user input can never alter query syntax."
                },
                {
                    "title": "Broken Access Control (IDOR) Quiz",
                    "question": "If `/courses/5/edit` only checks `@login_required` and `role == 'instructor'` without checking `course.instructor_id == current_user.id`, what vulnerability exists?",
                    "option_a": "Buffer Overflow",
                    "option_b": "Broken Object Level Authorization (IDOR)",
                    "option_c": "DNS Spoofing",
                    "option_d": "Clickjacking",
                    "correct_option": "B",
                    "explanation": "Any logged-in instructor could modify course ID 5 belonging to a different instructor—a classic Broken Object Level Authorization / IDOR flaw."
                }
            ]
        },

        # 14. Java & Spring Boot (Paid)
        {
            "title": "Java Object-Oriented Programming & Spring Boot",
            "category": "Java",
            "level": "Intermediate",
            "price": 64.99,
            "instructor_email": "maya.patel@learnhub.com",
            "description": "Write clean enterprise Java with Collections, Streams, and Records, then build RESTful microservices with Spring Boot, dependency injection, and Spring Data JPA.",
            "lessons": [
                {
                    "title": "1. Modern Java Records, Streams & Collections",
                    "video_url": "https://www.youtube.com/watch?v=eIrMbAQSU34",
                    "content": """# Java Records & Stream Pipelines

Java 17+ `record` classes give concise immutable data carriers, while `Stream` pipelines process collections declaratively.

```java
import java.util.List;

public class CatalogDemo {
    public record Course(int id, String title, double price, boolean published) {}

    public static void main(String[] args) {
        List<Course> catalog = List.of(
            new Course(1, "Python Basics", 0.0, true),
            new Course(2, "Spring Boot APIs", 64.99, true),
            new Course(3, "Draft Course", 29.99, false)
        );

        List<String> paidTitles = catalog.stream()
            .filter(Course::published)
            .filter(c -> c.price() > 0)
            .map(c -> c.title() + " ($" + c.price() + ")")
            .toList();

        System.out.println("Paid courses: " + paidTitles);
    }
}
```"""
                },
                {
                    "title": "2. Spring Boot REST Controllers & Services",
                    "video_url": "https://www.youtube.com/watch?v=9SGDpanrc8U",
                    "content": """# Spring Boot REST Controller & Constructor Injection

Prefer constructor injection in Spring Boot services and controllers for easy unit testing and immutability.

```java
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;

@RestController
@RequestMapping("/api/courses")
public class CourseController {
    private final CourseService courseService;

    public CourseController(CourseService courseService) {
        this.courseService = courseService;
    }

    @GetMapping
    public List<CourseDto> listCourses(@RequestParam(required = false) String pricing) {
        return courseService.findCourses(pricing);
    }

    @GetMapping("/{id}")
    public ResponseEntity<CourseDto> getCourse(@PathVariable Long id) {
        return courseService.findById(id)
            .map(ResponseEntity::ok)
            .orElse(ResponseEntity.notFound().build());
    }
}
```"""
                },
                {
                    "title": "3. Spring Data JPA Entities & Repositories",
                    "video_url": "https://www.youtube.com/watch?v=8SGI_XS5OPw",
                    "content": """# Spring Data JPA Entities & Derived Queries

Spring Data generates SQL queries directly from repository method signatures.

```java
import jakarta.persistence.*;
import org.springframework.data.jpa.repository.JpaRepository;
import java.math.BigDecimal;
import java.util.List;

@Entity
@Table(name = "courses")
public class CourseEntity {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false, length = 180)
    private String title;

    @Column(nullable = false)
    private BigDecimal price = BigDecimal.ZERO;
}

public interface CourseRepository extends JpaRepository<CourseEntity, Long> {
    List<CourseEntity> findByPriceGreaterThan(BigDecimal amount);
    List<CourseEntity> findByPriceEquals(BigDecimal amount);
}
```"""
                }
            ],
            "quizzes": [
                {
                    "title": "Java Record Immutability Quiz",
                    "question": "What does declaring `public record Course(int id, String title) {}` in Java automatically generate?",
                    "option_a": "Mutable setter methods for every field",
                    "option_b": "Private final fields, canonical constructor, accessor methods, `equals`, `hashCode`, and `toString`",
                    "option_c": "An SQL database table",
                    "option_d": "Thread-local variables",
                    "correct_option": "B",
                    "explanation": "Java records are immutable data-carrier classes that automatically synthesize final fields, constructor, getters (`id()`, `title()`), `equals`, `hashCode`, and `toString`."
                },
                {
                    "title": "Spring Dependency Injection Best Practice Quiz",
                    "question": "Which form of dependency injection is recommended in modern Spring Boot applications?",
                    "option_a": "Field injection with `@Autowired` on private fields",
                    "option_b": "Constructor injection with `final` fields",
                    "option_c": "Static global variables",
                    "option_d": "XML bean definitions only",
                    "correct_option": "B",
                    "explanation": "Constructor injection makes dependencies explicit, allows `final` fields, and lets you instantiate classes in plain unit tests without a Spring container."
                }
            ]
        },

        # 15. Modern C++ Systems Programming (Paid)
        {
            "title": "Modern C++ Systems Programming & Memory Management",
            "category": "C++",
            "level": "Advanced",
            "price": 74.99,
            "instructor_email": "sarah.jenkins@learnhub.com",
            "description": "Write fast, memory-safe Modern C++ (C++17/C++20) using RAII, smart pointers (`unique_ptr`, `shared_ptr`), STL algorithms, move semantics, and thread synchronization.",
            "lessons": [
                {
                    "title": "1. RAII & Smart Pointers (`unique_ptr` and `shared_ptr`)",
                    "video_url": "https://www.youtube.com/watch?v=UOB7-B2MfwA",
                    "content": """# RAII & Smart Pointers

Avoid manual `new`/`delete`. Wrap dynamic ownership in `std::unique_ptr` so memory is freed automatically when scope exits.

```cpp
#include <iostream>
#include <memory>
#include <string>

class CourseResource {
public:
    explicit CourseResource(std::string name) : name_(std::move(name)) {
        std::cout << "Loaded: " << name_ << "\\n";
    }
    ~CourseResource() {
        std::cout << "Released: " << name_ << "\\n";
    }
    const std::string& name() const { return name_; }

private:
    std::string name_;
};

int main() {
    auto res = std::make_unique<CourseResource>("C++ Memory Lab");
    std::cout << "Active resource: " << res->name() << "\\n";
    return 0; // Automatically invokes ~CourseResource()
}
```"""
                },
                {
                    "title": "2. STL Containers, Lambdas & Ranges",
                    "video_url": "https://www.youtube.com/watch?v=8jLOx1hD3_o",
                    "content": """# STL Containers & Algorithms

Combine `std::vector`, `std::sort`, and lambdas for zero-overhead expressive data processing.

```cpp
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

struct CourseItem {
    std::string title;
    double price;
};

int main() {
    std::vector<CourseItem> courses = {
        {"Systems C++", 74.99},
        {"Git Basics", 0.0},
        {"Algorithms", 49.99}
    };

    // Sort descending by price using a lambda comparator
    std::sort(courses.begin(), courses.end(), [](const auto& a, const auto& b) {
        return a.price > b.price;
    });

    for (const auto& c : courses) {
        std::cout << c.title << ": $" << c.price << "\\n";
    }
    return 0;
}
```"""
                },
                {
                    "title": "3. Thread-Safe Concurrency with `std::mutex` & `lock_guard`",
                    "video_url": "https://www.youtube.com/watch?v=LL8ixNxsdfg",
                    "content": """# Thread Synchronization with `std::lock_guard`

Protect shared counters across worker threads using `std::mutex` and RAII `std::lock_guard` so locks always release even if exceptions occur.

```cpp
#include <iostream>
#include <mutex>
#include <thread>
#include <vector>

int main() {
    int enrollments = 0;
    std::mutex mtx;

    auto worker = [&]() {
        for (int i = 0; i < 1000; ++i) {
            std::lock_guard<std::mutex> lock(mtx);
            ++enrollments;
        }
    };

    std::vector<std::thread> threads;
    for (int t = 0; t < 4; ++t) {
        threads.emplace_back(worker);
    }
    for (auto& th : threads) {
        th.join();
    }

    std::cout << "Total safe enrollments: " << enrollments << "\\n"; // 4000
    return 0;
}
```"""
                }
            ],
            "quizzes": [
                {
                    "title": "C++ std::unique_ptr Ownership Quiz",
                    "question": "Can a `std::unique_ptr<T>` be copied to another `std::unique_ptr<T>` using regular assignment `ptr2 = ptr1;`?",
                    "option_a": "Yes, it increments a reference count",
                    "option_b": "No, `unique_ptr` enforces exclusive ownership and must be transferred using `std::move(ptr1)`",
                    "option_c": "Yes, both pointers delete the object at scope exit",
                    "option_d": "Only for primitive types like `int`",
                    "correct_option": "B",
                    "explanation": "`std::unique_ptr` deletes its copy constructor and copy assignment operator to guarantee single ownership; ownership transfers explicitly via `std::move`."
                },
                {
                    "title": "C++ lock_guard RAII Quiz",
                    "question": "Why is `std::lock_guard<std::mutex>` preferred over manually calling `mtx.lock()` and `mtx.unlock()`?",
                    "option_a": "It locks faster by skipping the OS kernel",
                    "option_b": "Its destructor automatically unlocks the mutex when leaving scope, preventing deadlocks on early returns or exceptions",
                    "option_c": "It allows copying mutexes between threads",
                    "option_d": "It converts mutexes into lock-free atomics",
                    "correct_option": "B",
                    "explanation": "`std::lock_guard` follows RAII: it acquires the mutex on construction and guarantees release on destruction regardless of how the scope exits."
                }
            ]
        }
    ]

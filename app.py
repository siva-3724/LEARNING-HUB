import io
import os
import sys
import traceback
import uuid
from datetime import datetime
from functools import wraps

from dotenv import load_dotenv
from flask import (
    Flask, render_template, redirect, url_for, request, flash, abort, jsonify
)
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import inspect, text
from flask_login import (
    LoginManager, UserMixin, login_user, logout_user,
    login_required, current_user
)
from werkzeug.security import generate_password_hash, check_password_hash

load_dotenv()

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-only-change-me")
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
    "DATABASE_URL",
    "sqlite:///learnhub.db"  # Defaults to learnhub.db; MySQL or custom configured via DATABASE_URL
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = "login"


# -------------------- DATABASE MODELS --------------------

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="student")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(180), nullable=False)
    description = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(80), nullable=False, default="General")
    course_type = db.Column(db.String(20), nullable=False, default="technical")
    level = db.Column(db.String(30), nullable=False, default="Beginner")
    price = db.Column(db.Float, nullable=False, default=0.0)
    instructor_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    published = db.Column(db.Boolean, default=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    instructor = db.relationship("User", backref="courses")
    lessons = db.relationship(
        "Lesson", backref="course", cascade="all, delete-orphan",
        order_by="Lesson.position"
    )
    quizzes = db.relationship("Quiz", backref="course", cascade="all, delete-orphan")
    payments = db.relationship("Payment", backref="course", cascade="all, delete-orphan")

    @property
    def is_technical(self):
        return (self.course_type or "technical") == "technical"

    @property
    def course_type_label(self):
        return "Technical" if self.is_technical else "Non-Technical"

    @property
    def is_free(self):
        return (self.price or 0.0) <= 0.0

    @property
    def formatted_price(self):
        if self.is_free:
            return "Free"
        return f"${self.price:.2f}"


class Lesson(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey("course.id"), nullable=False)
    title = db.Column(db.String(180), nullable=False)
    content = db.Column(db.Text, nullable=False, default="")
    video_url = db.Column(db.String(500), nullable=True)
    position = db.Column(db.Integer, nullable=False, default=1)


class Enrollment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey("course.id"), nullable=False)
    enrolled_at = db.Column(db.DateTime, default=datetime.utcnow)
    __table_args__ = (
        db.UniqueConstraint("student_id", "course_id", name="unique_enrollment"),
    )
    student = db.relationship("User", backref="enrollments")
    course = db.relationship("Course", backref="enrollments")


class LessonProgress(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    enrollment_id = db.Column(db.Integer, db.ForeignKey("enrollment.id"), nullable=False)
    lesson_id = db.Column(db.Integer, db.ForeignKey("lesson.id"), nullable=False)
    completed = db.Column(db.Boolean, default=False, nullable=False)
    __table_args__ = (
        db.UniqueConstraint("enrollment_id", "lesson_id", name="unique_lesson_progress"),
    )


class Quiz(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey("course.id"), nullable=False)
    title = db.Column(db.String(180), nullable=False)
    question = db.Column(db.Text, nullable=False)
    option_a = db.Column(db.String(250), nullable=False)
    option_b = db.Column(db.String(250), nullable=False)
    option_c = db.Column(db.String(250), nullable=False)
    option_d = db.Column(db.String(250), nullable=False)
    correct_option = db.Column(db.String(1), nullable=False)
    explanation = db.Column(db.Text, nullable=True, default="")


class QuizAttempt(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    quiz_id = db.Column(db.Integer, db.ForeignKey("quiz.id"), nullable=False)
    student_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    selected_option = db.Column(db.String(1), nullable=False)
    score = db.Column(db.Integer, nullable=False)
    submitted_at = db.Column(db.DateTime, default=datetime.utcnow)
    quiz = db.relationship("Quiz", backref="attempts")


class Payment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey("course.id"), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    payment_method = db.Column(db.String(40), nullable=False, default="Card")
    transaction_id = db.Column(db.String(64), unique=True, nullable=False)
    status = db.Column(db.String(20), nullable=False, default="completed")
    paid_at = db.Column(db.DateTime, default=datetime.utcnow)

    student = db.relationship("User", backref="payments")


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


def role_required(*roles):
    def decorator(view):
        @wraps(view)
        @login_required
        def wrapped(*args, **kwargs):
            if current_user.role not in roles:
                abort(403)
            return view(*args, **kwargs)
        return wrapped
    return decorator


def owns_course(course):
    return current_user.role == "admin" or course.instructor_id == current_user.id


def is_enrolled(course_id):
    return Enrollment.query.filter_by(
        student_id=current_user.id, course_id=course_id
    ).first() is not None


def has_paid_for_course(course_id, student_id):
    return Payment.query.filter_by(
        student_id=student_id, course_id=course_id, status="completed"
    ).first()


def parse_course_type(raw_value):
    """Normalize course_type to 'technical' or 'non_technical'."""
    val = (raw_value or "technical").strip().lower()
    return val if val in ("technical", "non_technical") else "technical"


def parse_course_pricing(form):
    """Parse and validate free/paid course pricing fields from a form submission."""
    pricing_type = form.get("pricing_type", "free").strip().lower()
    if pricing_type == "free":
        return 0.0, None
    raw_price = form.get("price", "").strip()
    try:
        price = round(float(raw_price), 2)
    except (TypeError, ValueError):
        return None, "Enter a valid numeric price for a paid course."
    if price <= 0 or price > 9999.99:
        return None, "Paid course price must be between $0.01 and $9,999.99."
    return price, None


def course_progress(course_id, student_id):
    enrollment = Enrollment.query.filter_by(
        student_id=student_id, course_id=course_id
    ).first()
    if not enrollment:
        return 0
    total = Lesson.query.filter_by(course_id=course_id).count()
    if total == 0:
        return 0
    completed = LessonProgress.query.filter_by(
        enrollment_id=enrollment.id, completed=True
    ).count()
    return round(completed * 100 / total)


# -------------------- PUBLIC & CORE PAGES --------------------

@app.route("/")
def index():
    q = request.args.get("q", "").strip()
    selected_type = request.args.get("course_type", "").strip().lower()
    selected_category = request.args.get("category", "").strip()
    selected_level = request.args.get("level", "").strip()
    selected_pricing = request.args.get("pricing", "").strip().lower()

    if selected_type not in ("technical", "non_technical"):
        selected_type = ""

    query = Course.query.filter_by(published=True)
    if q:
        query = query.filter(
            db.or_(Course.title.ilike(f"%{q}%"),
                   Course.description.ilike(f"%{q}%"),
                   Course.category.ilike(f"%{q}%"))
        )
    if selected_type:
        query = query.filter(Course.course_type == selected_type)
    if selected_category and selected_category.lower() != "all":
        query = query.filter(Course.category.ilike(selected_category))
    if selected_level and selected_level.lower() != "all":
        query = query.filter(Course.level == selected_level)
    if selected_pricing == "free":
        query = query.filter(Course.price <= 0)
    elif selected_pricing == "paid":
        query = query.filter(Course.price > 0)

    courses = query.order_by(Course.created_at.desc()).all()
    technical_courses = [c for c in courses if c.is_technical]
    non_technical_courses = [c for c in courses if not c.is_technical]

    # Get distinct categories (scoped by selected track when filtered)
    cat_query = db.session.query(Course.category).filter_by(published=True)
    if selected_type:
        cat_query = cat_query.filter(Course.course_type == selected_type)
    all_categories = sorted({c[0] for c in cat_query.all()})

    return render_template(
        "index.html",
        courses=courses,
        technical_courses=technical_courses,
        non_technical_courses=non_technical_courses,
        q=q,
        categories=all_categories,
        selected_type=selected_type,
        selected_category=selected_category,
        selected_level=selected_level,
        selected_pricing=selected_pricing
    )


@app.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        role = request.form.get("role", "student")

        if not name or not email or len(password) < 8:
            flash("Enter your name, a valid email, and a password of at least 8 characters.", "error")
        elif role not in ("student", "instructor"):
            flash("Choose a valid account type.", "error")
        elif User.query.filter_by(email=email).first():
            flash("That email is already registered.", "error")
        else:
            user = User(name=name, email=email, role=role)
            user.set_password(password)
            db.session.add(user)
            db.session.commit()
            login_user(user)
            flash("Your account was created successfully! Welcome to LearnHub.", "success")
            return redirect(url_for("dashboard"))
    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        user = User.query.filter_by(email=email).first()
        if user and user.check_password(password):
            login_user(user)
            flash(f"Welcome back, {user.name}!", "success")
            return redirect(url_for("dashboard"))
        flash("Email or password is incorrect.", "error")
    return render_template("login.html")


@app.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    flash("You have logged out.", "success")
    return redirect(url_for("index"))


# -------------------- DASHBOARDS --------------------

@app.route("/dashboard")
@login_required
def dashboard():
    if current_user.role == "admin":
        return redirect(url_for("admin_dashboard"))
    if current_user.role == "instructor":
        courses = Course.query.filter_by(instructor_id=current_user.id).all()
        total_students = db.session.query(Enrollment).join(Course).filter(
            Course.instructor_id == current_user.id
        ).count()
        total_revenue = db.session.query(
            db.func.coalesce(db.func.sum(Payment.amount), 0.0)
        ).join(Course).filter(
            Course.instructor_id == current_user.id,
            Payment.status == "completed"
        ).scalar() or 0.0
        return render_template(
            "instructor_dashboard.html",
            courses=courses,
            technical_courses=[c for c in courses if c.is_technical],
            non_technical_courses=[c for c in courses if not c.is_technical],
            total_students=total_students,
            total_revenue=total_revenue
        )

    enrollments = Enrollment.query.filter_by(student_id=current_user.id).all()
    rows = [{
        "course": e.course,
        "progress": course_progress(e.course_id, current_user.id),
        "payment": has_paid_for_course(e.course_id, current_user.id)
    } for e in enrollments]
    technical_rows = [r for r in rows if r["course"].is_technical]
    non_technical_rows = [r for r in rows if not r["course"].is_technical]
    payments = Payment.query.filter_by(
        student_id=current_user.id, status="completed"
    ).order_by(Payment.paid_at.desc()).all()
    return render_template(
        "student_dashboard.html",
        rows=rows,
        technical_rows=technical_rows,
        non_technical_rows=non_technical_rows,
        payments=payments
    )


# -------------------- COURSE MANAGEMENT --------------------

@app.route("/courses/new", methods=["GET", "POST"])
@role_required("instructor", "admin")
def new_course():
    default_type = parse_course_type(request.args.get("course_type"))
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        category = request.form.get("category", "General").strip()
        course_type = parse_course_type(request.form.get("course_type"))
        level = request.form.get("level", "Beginner")
        price, price_error = parse_course_pricing(request.form)

        if not title or not description:
            flash("Course title and description are required.", "error")
        elif price_error:
            flash(price_error, "error")
        else:
            course = Course(
                title=title, description=description, category=category,
                course_type=course_type, level=level, price=price,
                instructor_id=current_user.id,
                published=(current_user.role == "admin" or current_user.role == "instructor")
            )
            db.session.add(course)
            db.session.commit()
            flash("Course created. Add lessons and assessments next.", "success")
            return redirect(url_for("course_detail", course_id=course.id))
    return render_template("course_form.html", is_edit=False, default_type=default_type)


@app.route("/courses/<int:course_id>")
def course_detail(course_id):
    course = Course.query.get_or_404(course_id)
    if not course.published and (
        not current_user.is_authenticated or not owns_course(course)
    ):
        abort(404)
    enrolled = current_user.is_authenticated and current_user.role == "student" and is_enrolled(course.id)
    payment = (
        has_paid_for_course(course.id, current_user.id)
        if current_user.is_authenticated and current_user.role == "student"
        else None
    )

    completed_lessons = set()
    progress = 0
    if enrolled:
        enrollment = Enrollment.query.filter_by(
            student_id=current_user.id, course_id=course.id
        ).first()
        if enrollment:
            completed_lessons = {
                lp.lesson_id for lp in LessonProgress.query.filter_by(
                    enrollment_id=enrollment.id, completed=True
                ).all()
            }
        progress = course_progress(course.id, current_user.id)

    quiz_scores = {}
    if current_user.is_authenticated and current_user.role == "student":
        attempts = QuizAttempt.query.filter_by(student_id=current_user.id).all()
        for a in attempts:
            if a.quiz and a.quiz.course_id == course.id:
                quiz_scores[a.quiz_id] = max(quiz_scores.get(a.quiz_id, 0), a.score)

    return render_template(
        "course_detail.html",
        course=course,
        enrolled=enrolled,
        payment=payment,
        completed_lessons=completed_lessons,
        progress=progress,
        quiz_scores=quiz_scores
    )


@app.route("/courses/<int:course_id>/edit", methods=["GET", "POST"])
@role_required("instructor", "admin")
def edit_course(course_id):
    course = Course.query.get_or_404(course_id)
    if not owns_course(course):
        abort(403)
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        category = request.form.get("category", "General").strip()
        course_type = parse_course_type(request.form.get("course_type"))
        level = request.form.get("level", "Beginner")
        price, price_error = parse_course_pricing(request.form)

        if not title or not description:
            flash("Course title and description are required.", "error")
        elif price_error:
            flash(price_error, "error")
        else:
            course.title = title
            course.description = description
            course.category = category
            course.course_type = course_type
            course.level = level
            course.price = price
            if current_user.role == "admin":
                course.published = (request.form.get("published") == "1")
            db.session.commit()
            flash("Course updated successfully.", "success")
            return redirect(url_for("course_detail", course_id=course.id))
    return render_template("course_form.html", course=course, is_edit=True)


@app.route("/courses/<int:course_id>/delete", methods=["POST"])
@role_required("instructor", "admin")
def delete_course(course_id):
    course = Course.query.get_or_404(course_id)
    if not owns_course(course):
        abort(403)
    title = course.title
    # Remove dependent progress, enrollments, and quiz attempts before deleting course
    enrollment_ids = [e.id for e in Enrollment.query.filter_by(course_id=course.id).all()]
    if enrollment_ids:
        LessonProgress.query.filter(LessonProgress.enrollment_id.in_(enrollment_ids)).delete(synchronize_session=False)
    lesson_ids = [l.id for l in course.lessons]
    if lesson_ids:
        LessonProgress.query.filter(LessonProgress.lesson_id.in_(lesson_ids)).delete(synchronize_session=False)
    Enrollment.query.filter_by(course_id=course.id).delete(synchronize_session=False)
    quiz_ids = [q.id for q in course.quizzes]
    if quiz_ids:
        QuizAttempt.query.filter(QuizAttempt.quiz_id.in_(quiz_ids)).delete(synchronize_session=False)
    db.session.delete(course)
    db.session.commit()
    flash(f"Course '{title}' has been deleted.", "info")
    return redirect(url_for("dashboard"))


@app.route("/courses/<int:course_id>/enroll", methods=["POST"])
@role_required("student")
def enroll(course_id):
    course = Course.query.get_or_404(course_id)
    if not course.published:
        abort(404)
    if is_enrolled(course.id):
        flash("You are already enrolled in this course.", "info")
        return redirect(url_for("course_detail", course_id=course.id))

    if not course.is_free and not has_paid_for_course(course.id, current_user.id):
        flash(f"This is a paid course ({course.formatted_price}). Complete checkout to enroll.", "info")
        return redirect(url_for("checkout", course_id=course.id))

    db.session.add(Enrollment(student_id=current_user.id, course_id=course.id))
    db.session.commit()
    flash("You are enrolled! Enjoy learning.", "success")
    return redirect(url_for("course_detail", course_id=course.id))


@app.route("/courses/<int:course_id>/checkout", methods=["GET", "POST"])
@role_required("student")
def checkout(course_id):
    course = Course.query.get_or_404(course_id)
    if not course.published:
        abort(404)
    if is_enrolled(course.id):
        flash("You are already enrolled in this course.", "info")
        return redirect(url_for("course_detail", course_id=course.id))
    if course.is_free:
        return redirect(url_for("course_detail", course_id=course.id))

    existing_payment = has_paid_for_course(course.id, current_user.id)
    if existing_payment:
        db.session.add(Enrollment(student_id=current_user.id, course_id=course.id))
        db.session.commit()
        flash("Payment already verified! You are now enrolled in this course.", "success")
        return redirect(url_for("course_detail", course_id=course.id))

    if request.method == "POST":
        payment_method = request.form.get("payment_method", "Card").strip()
        cardholder = request.form.get("cardholder_name", "").strip()
        card_number = request.form.get("card_number", "").replace(" ", "").strip()
        upi_id = request.form.get("upi_id", "").strip()

        if payment_method not in ("Card", "UPI", "NetBanking"):
            flash("Select a valid payment method.", "error")
        elif payment_method == "Card" and (not cardholder or len(card_number) < 12 or not card_number.isdigit()):
            flash("Enter a valid cardholder name and at least 12 digits for card number.", "error")
        elif payment_method == "UPI" and ("@" not in upi_id or len(upi_id) < 5):
            flash("Enter a valid UPI ID (e.g. name@upi).", "error")
        else:
            txn_id = f"TXN-{uuid.uuid4().hex[:10].upper()}"
            payment = Payment(
                student_id=current_user.id,
                course_id=course.id,
                amount=course.price,
                payment_method=payment_method,
                transaction_id=txn_id,
                status="completed"
            )
            enrollment = Enrollment(student_id=current_user.id, course_id=course.id)
            db.session.add(payment)
            db.session.add(enrollment)
            db.session.commit()
            flash(
                f"Payment of {course.formatted_price} successful (Ref: {txn_id})! You are now enrolled.",
                "success"
            )
            return redirect(url_for("course_detail", course_id=course.id))

    return render_template("checkout.html", course=course)


@app.route("/courses/<int:course_id>/unenroll", methods=["POST"])
@role_required("student")
def unenroll(course_id):
    enrollment = Enrollment.query.filter_by(
        student_id=current_user.id, course_id=course_id
    ).first_or_404()
    LessonProgress.query.filter_by(enrollment_id=enrollment.id).delete()
    db.session.delete(enrollment)
    db.session.commit()
    flash("You have unenrolled from the course.", "info")
    return redirect(url_for("dashboard"))


@app.route("/courses/<int:course_id>/certificate")
@login_required
def certificate(course_id):
    course = Course.query.get_or_404(course_id)
    progress = course_progress(course.id, current_user.id)
    if progress < 100 and current_user.role != "admin":
        flash("Complete 100% of the lessons to view your certificate of completion.", "info")
        return redirect(url_for("course_detail", course_id=course.id))
    return render_template(
        "certificate.html",
        course=course,
        student=current_user,
        issue_date=datetime.utcnow().strftime("%B %d, %Y")
    )


# -------------------- LESSON MANAGEMENT --------------------

@app.route("/courses/<int:course_id>/lessons/new", methods=["GET", "POST"])
@role_required("instructor", "admin")
def new_lesson(course_id):
    course = Course.query.get_or_404(course_id)
    if not owns_course(course):
        abort(403)
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()
        video_url = request.form.get("video_url", "").strip()
        if not title:
            flash("Lesson title is required.", "error")
        else:
            lesson = Lesson(
                course_id=course.id,
                title=title,
                content=content,
                video_url=video_url,
                position=Lesson.query.filter_by(course_id=course.id).count() + 1
            )
            db.session.add(lesson)
            db.session.commit()
            flash("Lesson added successfully.", "success")
            return redirect(url_for("course_detail", course_id=course.id))
    return render_template("lesson_form.html", course=course, is_edit=False)


@app.route("/lessons/<int:lesson_id>")
@login_required
def view_lesson(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    course = lesson.course

    can_view = (
        current_user.role == "admin"
        or (current_user.role == "instructor" and owns_course(course))
        or (current_user.role == "instructor" and course.published)
        or is_enrolled(course.id)
    )
    if not can_view:
        flash("Please enroll in this course to view its lessons.", "info")
        return redirect(url_for("course_detail", course_id=course.id))

    enrollment = Enrollment.query.filter_by(
        student_id=current_user.id, course_id=course.id
    ).first() if current_user.role == "student" else None

    progress = LessonProgress.query.filter_by(
        enrollment_id=enrollment.id, lesson_id=lesson.id
    ).first() if enrollment else None

    # Previous and next lesson navigation
    all_lessons = Lesson.query.filter_by(course_id=course.id).order_by(Lesson.position, Lesson.id).all()
    current_idx = next((i for i, l in enumerate(all_lessons) if l.id == lesson.id), 0)
    prev_lesson = all_lessons[current_idx - 1] if current_idx > 0 else None
    next_lesson = all_lessons[current_idx + 1] if current_idx < len(all_lessons) - 1 else None

    return render_template(
        "lesson.html",
        lesson=lesson,
        course=course,
        completed=bool(progress and progress.completed),
        prev_lesson=prev_lesson,
        next_lesson=next_lesson,
        lesson_index=current_idx + 1,
        total_lessons=len(all_lessons)
    )


@app.route("/lessons/<int:lesson_id>/edit", methods=["GET", "POST"])
@role_required("instructor", "admin")
def edit_lesson(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    if not owns_course(lesson.course):
        abort(403)
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()
        video_url = request.form.get("video_url", "").strip()
        position = request.form.get("position", type=int) or lesson.position

        if not title:
            flash("Lesson title is required.", "error")
        else:
            lesson.title = title
            lesson.content = content
            lesson.video_url = video_url
            lesson.position = position
            db.session.commit()
            flash("Lesson updated successfully.", "success")
            return redirect(url_for("view_lesson", lesson_id=lesson.id))
    return render_template("lesson_form.html", course=lesson.course, lesson=lesson, is_edit=True)


@app.route("/lessons/<int:lesson_id>/delete", methods=["POST"])
@role_required("instructor", "admin")
def delete_lesson(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    course_id = lesson.course_id
    if not owns_course(lesson.course):
        abort(403)
    LessonProgress.query.filter_by(lesson_id=lesson.id).delete()
    db.session.delete(lesson)
    db.session.commit()
    flash("Lesson removed.", "info")
    return redirect(url_for("course_detail", course_id=course_id))


@app.route("/lessons/<int:lesson_id>/complete", methods=["POST"])
@role_required("student")
def complete_lesson(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    enrollment = Enrollment.query.filter_by(
        student_id=current_user.id, course_id=lesson.course_id
    ).first_or_404()
    progress = LessonProgress.query.filter_by(
        enrollment_id=enrollment.id, lesson_id=lesson.id
    ).first()
    if not progress:
        progress = LessonProgress(enrollment_id=enrollment.id, lesson_id=lesson.id)
        db.session.add(progress)
    progress.completed = True
    db.session.commit()
    flash(f"Completed '{lesson.title}'! ✓", "success")

    next_url = request.form.get("next_url")
    if next_url:
        return redirect(next_url)
    return redirect(url_for("view_lesson", lesson_id=lesson.id))


# -------------------- QUIZZES --------------------

@app.route("/courses/<int:course_id>/quiz/new", methods=["GET", "POST"])
@role_required("instructor", "admin")
def new_quiz(course_id):
    course = Course.query.get_or_404(course_id)
    if not owns_course(course):
        abort(403)
    if request.method == "POST":
        fields = ["title", "question", "option_a", "option_b", "option_c", "option_d", "explanation"]
        values = {field: request.form.get(field, "").strip() for field in fields}
        correct = request.form.get("correct_option", "").upper()
        required_keys = ["title", "question", "option_a", "option_b", "option_c", "option_d"]
        if not all(values[k] for k in required_keys) or correct not in ("A", "B", "C", "D"):
            flash("Fill all required fields and choose the correct option (A, B, C, or D).", "error")
        else:
            quiz = Quiz(course_id=course.id, **values, correct_option=correct)
            db.session.add(quiz)
            db.session.commit()
            flash("Quiz created successfully.", "success")
            return redirect(url_for("course_detail", course_id=course.id))
    return render_template("quiz_form.html", course=course, is_edit=False)


@app.route("/quizzes/<int:quiz_id>/edit", methods=["GET", "POST"])
@role_required("instructor", "admin")
def edit_quiz(quiz_id):
    quiz = Quiz.query.get_or_404(quiz_id)
    if not owns_course(quiz.course):
        abort(403)
    if request.method == "POST":
        fields = ["title", "question", "option_a", "option_b", "option_c", "option_d", "explanation"]
        values = {field: request.form.get(field, "").strip() for field in fields}
        correct = request.form.get("correct_option", "").upper()
        required_keys = ["title", "question", "option_a", "option_b", "option_c", "option_d"]
        if not all(values[k] for k in required_keys) or correct not in ("A", "B", "C", "D"):
            flash("Fill all required fields and choose the correct option.", "error")
        else:
            for k, v in values.items():
                setattr(quiz, k, v)
            quiz.correct_option = correct
            db.session.commit()
            flash("Quiz updated successfully.", "success")
            return redirect(url_for("course_detail", course_id=quiz.course_id))
    return render_template("quiz_form.html", course=quiz.course, quiz=quiz, is_edit=True)


@app.route("/quizzes/<int:quiz_id>/delete", methods=["POST"])
@role_required("instructor", "admin")
def delete_quiz(quiz_id):
    quiz = Quiz.query.get_or_404(quiz_id)
    course_id = quiz.course_id
    if not owns_course(quiz.course):
        abort(403)
    QuizAttempt.query.filter_by(quiz_id=quiz.id).delete()
    db.session.delete(quiz)
    db.session.commit()
    flash("Quiz deleted.", "info")
    return redirect(url_for("course_detail", course_id=course_id))


@app.route("/quizzes/<int:quiz_id>", methods=["GET", "POST"])
@login_required
def take_quiz(quiz_id):
    quiz = Quiz.query.get_or_404(quiz_id)
    course = quiz.course
    if current_user.role == "student" and not is_enrolled(quiz.course_id):
        if course.is_free:
            flash("Please enroll in this course to take its quizzes.", "info")
        else:
            flash(f"Purchase and enroll in this course ({course.formatted_price}) to unlock its quizzes.", "info")
        return redirect(url_for("course_detail", course_id=course.id))

    all_quizzes = Quiz.query.filter_by(course_id=quiz.course_id).order_by(Quiz.id).all()
    current_idx = next((i for i, q in enumerate(all_quizzes) if q.id == quiz.id), 0)
    next_quiz = all_quizzes[current_idx + 1] if current_idx < len(all_quizzes) - 1 else None
    prev_quiz = all_quizzes[current_idx - 1] if current_idx > 0 else None

    latest_attempt = QuizAttempt.query.filter_by(
        quiz_id=quiz.id, student_id=current_user.id
    ).order_by(QuizAttempt.submitted_at.desc()).first()

    if request.method == "POST":
        selected = request.form.get("answer", "").upper()
        if selected not in ("A", "B", "C", "D"):
            flash("Choose an answer before submitting.", "error")
        else:
            score = 1 if selected == quiz.correct_option else 0
            attempt = QuizAttempt(
                quiz_id=quiz.id, student_id=current_user.id,
                selected_option=selected, score=score
            )
            db.session.add(attempt)
            db.session.commit()
            return render_template(
                "quiz_result.html",
                quiz=quiz,
                course=course,
                attempt=attempt,
                next_quiz=next_quiz,
                quiz_index=current_idx + 1,
                total_quizzes=len(all_quizzes)
            )

    return render_template(
        "quiz.html",
        quiz=quiz,
        course=course,
        next_quiz=next_quiz,
        prev_quiz=prev_quiz,
        quiz_index=current_idx + 1,
        total_quizzes=len(all_quizzes),
        latest_attempt=latest_attempt
    )


# -------------------- CODE PLAYGROUND & RUNNER API --------------------

@app.route("/playground")
def playground():
    default_lang = request.args.get("lang", "python")
    return render_template("playground.html", default_lang=default_lang)


@app.route("/api/run-code", methods=["POST"])
def api_run_code():
    data = request.get_json(silent=True) or {}
    code = data.get("code", "")
    if not code or len(code) > 15000:
        return jsonify({"output": "Error: Code is empty or exceeds 15,000 characters."}), 400

    buffer = io.StringIO()
    old_stdout = sys.stdout
    old_stderr = sys.stderr
    sys.stdout = buffer
    sys.stderr = buffer
    try:
        # Safe execution environment
        safe_globals = {
            "__builtins__": {
                k: v for k, v in __builtins__.__dict__.items()
                if k not in ("eval", "exec", "open", "__import__", "compile", "globals", "locals")
            } if hasattr(__builtins__, "__dict__") else __builtins__
        }
        exec(code, safe_globals)
        output = buffer.getvalue()
        if not output:
            output = "(Code executed successfully with no output)"
    except Exception as e:
        output = f"Execution Error: {e}\n{traceback.format_exc()}"
    finally:
        sys.stdout = old_stdout
        sys.stderr = old_stderr

    return jsonify({"output": output})


# -------------------- ADMIN --------------------

@app.route("/admin")
@role_required("admin")
def admin_dashboard():
    selected_type = request.args.get("course_type", "").strip().lower()
    if selected_type not in ("technical", "non_technical"):
        selected_type = ""

    total_revenue = db.session.query(
        db.func.coalesce(db.func.sum(Payment.amount), 0.0)
    ).filter(Payment.status == "completed").scalar() or 0.0
    recent_payments = Payment.query.order_by(Payment.paid_at.desc()).limit(20).all()
    all_courses = Course.query.order_by(Course.created_at.desc()).all()
    technical_courses = [c for c in all_courses if c.is_technical]
    non_technical_courses = [c for c in all_courses if not c.is_technical]

    return render_template(
        "admin_dashboard.html",
        users=User.query.order_by(User.created_at.desc()).all(),
        courses=all_courses,
        technical_courses=technical_courses,
        non_technical_courses=non_technical_courses,
        selected_type=selected_type,
        enrollment_count=Enrollment.query.count(),
        total_revenue=total_revenue,
        recent_payments=recent_payments
    )


@app.route("/admin/courses/<int:course_id>/publish", methods=["POST"])
@role_required("admin")
def publish_course(course_id):
    course = Course.query.get_or_404(course_id)
    course.published = True
    db.session.commit()
    flash(f"Course '{course.title}' published.", "success")
    return redirect(url_for("admin_dashboard"))


def ensure_schema_migrations():
    """Safely add new columns (e.g., course.price, course.course_type) to pre-existing databases."""
    inspector = inspect(db.engine)
    if "course" in inspector.get_table_names():
        columns = {col["name"] for col in inspector.get_columns("course")}
        if "price" not in columns:
            db.session.execute(
                text("ALTER TABLE course ADD COLUMN price FLOAT NOT NULL DEFAULT 0.0")
            )
            db.session.commit()
        if "course_type" not in columns:
            db.session.execute(
                text("ALTER TABLE course ADD COLUMN course_type VARCHAR(20) NOT NULL DEFAULT 'technical'")
            )
            db.session.commit()


# -------------------- INITIALIZATION & AUTO-SEED --------------------

with app.app_context():
    ensure_schema_migrations()
    db.create_all()
    # Ensure default admin account exists
    if not User.query.filter_by(email="admin@example.com").first():
        admin = User(name="Platform Admin", email="admin@example.com", role="admin")
        admin.set_password("ChangeMe123!")
        db.session.add(admin)
        db.session.commit()

    # Automatically seed courses (technical + non-technical) if unpopulated
    lesson_count = Lesson.query.count()
    nontech_count = Course.query.filter_by(course_type="non_technical").count()
    if lesson_count == 0 or nontech_count == 0:
        try:
            from seed import run_seed
            run_seed(reset=False)
        except Exception as seed_err:
            print(f"Auto-seed warning: {seed_err}")
    elif Course.query.filter(Course.price > 0).count() == 0:
        # Backfill prices on pre-existing seeded courses so free and paid tiers appear
        try:
            from seed_data import get_seed_data
            _, seed_courses = get_seed_data()
            for c_data in seed_courses:
                if c_data.get("price", 0.0) > 0:
                    existing = Course.query.filter_by(title=c_data["title"]).first()
                    if existing and existing.price == 0.0:
                        existing.price = c_data["price"]
            db.session.commit()
        except Exception as backfill_err:
            print(f"Price backfill warning: {backfill_err}")


if __name__ == "__main__":
    app.run(debug=True)

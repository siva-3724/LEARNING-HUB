"""
Database seeder executable script.
Usage: python seed.py [--reset]
"""
import sys
from app import app, db, User, Course, Lesson, Quiz, Enrollment, LessonProgress
from seed_data import get_seed_data


def run_seed(reset: bool = False):
    with app.app_context():
        if reset:
            print("Resetting database schema...")
            db.drop_all()
            db.create_all()

        users_data, courses_data = get_seed_data()

        # 1. Seed or update users
        user_map = {}
        for u in users_data:
            existing = User.query.filter_by(email=u["email"]).first()
            if not existing:
                user = User(name=u["name"], email=u["email"], role=u["role"])
                user.set_password(u["password"])
                db.session.add(user)
                db.session.flush()
                user_map[u["email"]] = user
                print(f"Created user: {u['email']} ({u['role']})")
            else:
                user_map[u["email"]] = existing
                print(f"User already exists: {u['email']}")

        db.session.commit()

        # 2. Seed courses, lessons, quizzes
        for c_data in courses_data:
            existing_course = Course.query.filter_by(title=c_data["title"]).first()
            instructor = user_map.get(c_data["instructor_email"]) or User.query.filter_by(role="admin").first()

            if not existing_course:
                course = Course(
                    title=c_data["title"],
                    description=c_data["description"],
                    category=c_data["category"],
                    course_type=c_data.get("course_type", "technical"),
                    level=c_data["level"],
                    price=c_data.get("price", 0.0),
                    instructor_id=instructor.id,
                    published=True
                )
                db.session.add(course)
                db.session.flush()
                print(f"Added course: '{course.title}' ({course.course_type_label}, {course.formatted_price})")
            else:
                course = existing_course
                course.description = c_data["description"]
                course.category = c_data["category"]
                course.course_type = c_data.get("course_type", "technical")
                course.level = c_data["level"]
                course.price = c_data.get("price", 0.0)
                course.published = True
                print(f"Updated course: '{course.title}' ({course.course_type_label}, {course.formatted_price})")

            # Add lessons
            for idx, l_data in enumerate(c_data["lessons"], start=1):
                existing_lesson = Lesson.query.filter_by(course_id=course.id, title=l_data["title"]).first()
                if not existing_lesson:
                    lesson = Lesson(
                        course_id=course.id,
                        title=l_data["title"],
                        content=l_data["content"],
                        video_url=l_data.get("video_url", ""),
                        position=idx
                    )
                    db.session.add(lesson)
                    print(f"  + Lesson: {l_data['title']}")
                else:
                    existing_lesson.content = l_data["content"]
                    existing_lesson.video_url = l_data.get("video_url", "")
                    existing_lesson.position = idx

            # Add or update quizzes
            for q_data in c_data.get("quizzes", []):
                existing_quiz = Quiz.query.filter_by(course_id=course.id, title=q_data["title"]).first()
                if not existing_quiz:
                    quiz = Quiz(
                        course_id=course.id,
                        title=q_data["title"],
                        question=q_data["question"],
                        option_a=q_data["option_a"],
                        option_b=q_data["option_b"],
                        option_c=q_data["option_c"],
                        option_d=q_data["option_d"],
                        correct_option=q_data["correct_option"],
                        explanation=q_data.get("explanation", "")
                    )
                    db.session.add(quiz)
                    print(f"  ? Quiz: {q_data['title']}")
                else:
                    existing_quiz.question = q_data["question"]
                    existing_quiz.option_a = q_data["option_a"]
                    existing_quiz.option_b = q_data["option_b"]
                    existing_quiz.option_c = q_data["option_c"]
                    existing_quiz.option_d = q_data["option_d"]
                    existing_quiz.correct_option = q_data["correct_option"]
                    existing_quiz.explanation = q_data.get("explanation", "")

        # 3. Auto-enroll student Siva Prasath in Python and Web Dev for instant testing
        student_user = User.query.filter_by(email="psivaprasath70@gmail.com").first()
        if student_user:
            py_course = Course.query.filter(Course.title.ilike("%Python Programming Masterclass%")).first()
            if py_course:
                enr = Enrollment.query.filter_by(student_id=student_user.id, course_id=py_course.id).first()
                if not enr:
                    enr = Enrollment(student_id=student_user.id, course_id=py_course.id)
                    db.session.add(enr)
                    db.session.flush()
                    # Mark first lesson completed
                    first_lesson = Lesson.query.filter_by(course_id=py_course.id).first()
                    if first_lesson:
                        db.session.add(LessonProgress(enrollment_id=enr.id, lesson_id=first_lesson.id, completed=True))
                    print(f"Enrolled {student_user.name} in '{py_course.title}'")

        db.session.commit()
        print("Database seeding completed successfully!")


if __name__ == "__main__":
    should_reset = "--reset" in sys.argv
    run_seed(reset=should_reset)

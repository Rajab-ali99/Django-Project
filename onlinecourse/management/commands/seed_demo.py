from django.core.management.base import BaseCommand
from onlinecourse.models import Choice, Course, Instructor, Lesson, Question

class Command(BaseCommand):
    help = "Create sample course, lessons, questions and choices."
    def handle(self, *args, **kwargs):
        teacher, _ = Instructor.objects.get_or_create(name="Demo Instructor")
        course, _ = Course.objects.get_or_create(name="Introduction to Django", defaults={
            "description": "Learn Django models, migrations, views and templates.", "instructor": teacher})
        lessons = [
            ("What is Django?", "Django is a high-level Python web framework."),
            ("Models and migrations", "Models define data structures; migrations apply schema changes."),
            ("Views and templates", "Views handle requests and templates render HTML."),
        ]
        for i, (title, content) in enumerate(lessons, 1):
            Lesson.objects.get_or_create(course=course, title=title, defaults={"content": content, "order": i})
        exam = [
            ("What is Django?", [("A Python web framework", True), ("A database engine", False), ("A programming language", False)]),
            ("Which command creates migration files?", [("runserver", False), ("makemigrations", True), ("createsuperuser", False)]),
            ("What does a Django model represent?", [("A database structure", True), ("A browser window", False), ("A CSS stylesheet", False)]),
        ]
        for i, (prompt, choices) in enumerate(exam, 1):
            q, _ = Question.objects.get_or_create(course=course, prompt=prompt, defaults={"order": i, "marks": 1})
            for text, correct in choices:
                Choice.objects.get_or_create(question=q, text=text, defaults={"is_correct": correct})
        self.stdout.write(self.style.SUCCESS(f"Demo course ready: /courses/{course.pk}/"))

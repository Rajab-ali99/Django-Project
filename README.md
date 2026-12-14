# Django Course Assessment Final Project

## Setup (Windows PowerShell)
1. Extract the ZIP and open this folder in VS Code.
2. `py -m venv venv`
3. `.\venv\Scripts\Activate.ps1`
4. `pip install -r requirements.txt`
5. `python manage.py makemigrations onlinecourse`
6. `python manage.py migrate`
7. `python manage.py createsuperuser`
8. `python manage.py seed_demo`
9. `python manage.py runserver`

Open `http://127.0.0.1:8000/courses/1/` for the course and
`http://127.0.0.1:8000/admin/` for the admin site.

The demo exam has three questions. Log in as a student before submitting:
create a normal user in the admin (or register one through the Django shell).
The project uses SQLite, which is a relational SQL database.

## Rubric map
- Task 1: `onlinecourse/models.py` (Question, Choice, Submission)
- Task 2: `onlinecourse/admin.py` (seven model imports, QuestionInline,
  ChoiceInline, QuestionAdmin, LessonAdmin)
- Task 3: Django admin at `/admin/`
- Task 4: `onlinecourse/templates/onlinecourse/course_details_bootstrap.html`
- Task 5: `onlinecourse/views.py` (submit_exam, show_exam_result)
- Task 6: `onlinecourse/urls.py`
- Task 7: Submit the demo exam and screenshot the result page.

Useful checks: `python manage.py check` and `python manage.py test`.

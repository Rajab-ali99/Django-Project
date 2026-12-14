from django.urls import path
from . import views
urlpatterns = [
 path("courses/<int:course_id>/", views.course_details, name="course_details"),
 path("courses/<int:course_id>/submit/", views.submit_exam, name="submit_exam"),
 path("exam-results/<int:submission_id>/", views.show_exam_result, name="show_exam_result"),
]

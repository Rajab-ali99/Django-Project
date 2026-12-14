from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from .models import Choice, Course, Question

class ExamWorkflowTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username="student", password="test-password-123")
        self.course = Course.objects.create(name="Test course")
        q = Question.objects.create(course=self.course, prompt="Is Django a Python framework?")
        self.correct = Choice.objects.create(question=q, text="Yes", is_correct=True)
        Choice.objects.create(question=q, text="No", is_correct=False)

    def test_course_page_loads(self):
        response = self.client.get(reverse("course_details", args=[self.course.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test course")

    def test_login_required_for_exam_submission(self):
        response = self.client.post(reverse("submit_exam", args=[self.course.pk]),
                                    {f"question_{self.correct.question_id}": self.correct.pk})
        self.assertEqual(response.status_code, 302)

    def test_student_can_submit_exam_and_get_full_score(self):
        self.client.login(username="student", password="test-password-123")
        response = self.client.post(reverse("submit_exam", args=[self.course.pk]),
                                    {f"question_{self.correct.question_id}": self.correct.pk})
        self.assertEqual(response.status_code, 302)
        result = self.user.exam_submissions.get()
        self.assertEqual(result.score, 1)
        self.assertEqual(result.percentage, 100)

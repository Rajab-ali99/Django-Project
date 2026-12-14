from django.conf import settings
from django.db import models

class Instructor(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(blank=True)
    def __str__(self): return self.name

class Learner(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="learner_profile")
    name = models.CharField(max_length=100, blank=True)
    def __str__(self): return self.name or self.user.get_username()

class Course(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    instructor = models.ForeignKey(Instructor, on_delete=models.SET_NULL, null=True, blank=True, related_name="courses")
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.name

class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="lessons")
    title = models.CharField(max_length=200)
    content = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=1)
    class Meta: ordering = ["order", "id"]
    def __str__(self): return f"{self.course.name}: {self.title}"

class Question(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="questions")
    prompt = models.TextField()
    order = models.PositiveIntegerField(default=1)
    marks = models.PositiveIntegerField(default=1)
    class Meta: ordering = ["order", "id"]
    def __str__(self): return self.prompt[:80]

class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name="choices")
    text = models.CharField(max_length=500)
    is_correct = models.BooleanField(default=False)
    def __str__(self): return self.text

class Submission(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="submissions")
    learner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="exam_submissions")
    score = models.PositiveIntegerField(default=0)
    total_marks = models.PositiveIntegerField(default=0)
    submitted_at = models.DateTimeField(auto_now_add=True)
    class Meta: ordering = ["-submitted_at"]
    @property
    def percentage(self):
        return round(self.score / self.total_marks * 100, 2) if self.total_marks else 0
    def __str__(self): return f"{self.learner} — {self.course} ({self.score}/{self.total_marks})"

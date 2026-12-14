from django.contrib import admin
from .models import Choice, Course, Instructor, Learner, Lesson, Question, Submission

class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 2

class QuestionInline(admin.StackedInline):
    model = Question
    extra = 1

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ("prompt", "course", "order", "marks")
    list_filter = ("course",)
    search_fields = ("prompt",)
    inlines = [ChoiceInline]

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ("title", "course", "order")
    list_filter = ("course",)
    search_fields = ("title", "content")

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("name", "instructor", "created_at")
    search_fields = ("name", "description")
    inlines = [QuestionInline]

@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ("learner", "course", "score", "total_marks", "submitted_at")
    readonly_fields = ("score", "total_marks", "submitted_at")

admin.site.register(Instructor)
admin.site.register(Learner)
admin.site.register(Choice)

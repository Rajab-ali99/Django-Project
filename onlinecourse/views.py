from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import ExamSubmissionForm
from .models import Choice, Course, Submission

def course_details(request, course_id):
    course = get_object_or_404(Course.objects.prefetch_related("lessons", "questions__choices"), pk=course_id)
    return render(request, "onlinecourse/course_details_bootstrap.html",
                  {"course": course, "exam_form": ExamSubmissionForm(course=course)})

@login_required
@require_POST
def submit_exam(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    form = ExamSubmissionForm(request.POST, course=course)
    if not form.is_valid():
        messages.error(request, "Please answer every question before submitting.")
        return render(request, "onlinecourse/course_details_bootstrap.html",
                      {"course": course, "exam_form": form}, status=400)
    total = sum(q.marks for q in form.questions)
    score, answer_data = 0, {}
    for question in form.questions:
        selected = form.cleaned_data[f"question_{question.pk}"]
        correct = question.choices.filter(is_correct=True).first()
        is_correct = bool(selected.is_correct)
        if is_correct: score += question.marks
        answer_data[str(question.pk)] = {
            "selected_id": selected.pk, "correct_id": correct.pk if correct else None,
            "is_correct": is_correct,
        }
    submission = Submission.objects.create(course=course, learner=request.user, score=score, total_marks=total)
    request.session[f"exam_answers_{submission.pk}"] = answer_data
    return redirect("show_exam_result", submission_id=submission.pk)

@login_required
def show_exam_result(request, submission_id):
    submission = get_object_or_404(Submission.objects.select_related("course", "learner"), pk=submission_id)
    if submission.learner_id != request.user.id and not request.user.is_staff:
        messages.error(request, "You are not allowed to view this result.")
        return redirect("course_details", course_id=submission.course_id)
    saved = request.session.get(f"exam_answers_{submission.pk}", {})
    results = []
    for question in submission.course.questions.prefetch_related("choices").all():
        data = saved.get(str(question.pk), {})
        results.append({
            "question": question,
            "selected": Choice.objects.filter(pk=data.get("selected_id")).first(),
            "correct": Choice.objects.filter(pk=data.get("correct_id")).first(),
            "is_correct": data.get("is_correct", False),
        })
    return render(request, "onlinecourse/exam_result.html", {
        "submission": submission, "question_results": results,
        "passed": submission.percentage >= 70,
    })

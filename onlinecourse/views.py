
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import ExamSubmissionForm
from .models import (
    Choice,
    Course,
    Enrollment,
    Learner,
    Submission,
)


def course_details(request, course_id):
    course = get_object_or_404(
        Course.objects.prefetch_related("lessons", "questions__choices"),
        pk=course_id
    )

    return render(
        request,
        "onlinecourse/course_details_bootstrap.html",
        {
            "course": course,
            "exam_form": ExamSubmissionForm(course=course),
        }
    )


@login_required
@require_POST
def submit(request, course_id):
    course = get_object_or_404(Course, pk=course_id)

    form = ExamSubmissionForm(request.POST, course=course)

    if not form.is_valid():
        messages.error(
            request,
            "Please answer every question before submitting."
        )
        return render(
            request,
            "onlinecourse/course_details_bootstrap.html",
            {"course": course, "exam_form": form},
            status=400
        )

    learner, _ = Learner.objects.get_or_create(
        user=request.user,
        defaults={"name": request.user.get_username()}
    )

    enrollment, _ = Enrollment.objects.get_or_create(
        learner=learner,
        course=course
    )

    submission = Submission.objects.create(
        enrollment=enrollment,
        course=course,
        learner=request.user,
        score=0,
        total_marks=0
    )

    score = 0
    total_marks = 0

    for question in form.questions:
        selected_choice = form.cleaned_data[
            f"question_{question.pk}"
        ]

        submission.selected_choices.add(selected_choice)

        total_marks += question.marks

        if question.is_get_score([selected_choice.pk]):
            score += question.marks

    submission.score = score
    submission.total_marks = total_marks
    submission.save()

    return redirect(
        "show_exam_result",
        course_id=course.id,
        submission_id=submission.id
    )


@login_required
def show_exam_result(request, course_id, submission_id):

    submission = get_object_or_404(
        Submission.objects.select_related(
            "course", "learner", "enrollment"
        ).prefetch_related("selected_choices"),
        pk=submission_id,
        course_id=course_id
    )

    if (
        submission.learner_id != request.user.id
        and not request.user.is_staff
    ):
        messages.error(request, "You are not allowed to view this result.")
        return redirect(
            "course_details",
            course_id=submission.course_id
        )

    results = []

    for question in submission.course.questions.prefetch_related(
        "choices"
    ).all():

        selected = submission.selected_choices.filter(
            question=question
        ).first()

        correct = question.choices.filter(
            is_correct=True
        ).first()

        results.append({
            "question": question,
            "selected": selected,
            "correct": correct,
            "is_correct": (
                selected is not None
                and selected.is_correct
            ),
        })

    return render(
        request,
        "onlinecourse/exam_result_bootstrap.html",
        {
            "submission": submission,
            "question_results": results,
            "passed": submission.percentage >= 70,
        }
    )

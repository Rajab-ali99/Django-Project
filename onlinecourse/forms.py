
from django import forms


class ExamSubmissionForm(forms.Form):

    def __init__(self, *args, course, **kwargs):
        super().__init__(*args, **kwargs)

        self.questions = list(
            course.questions.prefetch_related("choices").all()
        )

        for question in self.questions:
            self.fields[f"question_{question.pk}"] = (
                forms.ModelChoiceField(
                    queryset=question.choices.all(),
                    widget=forms.RadioSelect,
                    empty_label=None,
                    label=question.question_text,
                    required=True
                )
            )

from django import forms
from .models import students

class StudentForm(forms.ModelForm):
    class Meta:
        model = students
        fields = '__all__'
    def clean_age(self):
        age=self.cleaned_data['age']

        if age<18:
            raise forms.ValidationError(
                "Student age ,ust be at least 18."
            )
        return age
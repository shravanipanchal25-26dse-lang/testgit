from django.forms import ModelForm
from .models import emp

class EmployeeForm(ModelForm) :

    class Meta:
        model = emp

        fields ={
        'name'
        'email',
        'department',
        'salary'
        }
from django.shortcuts import render, redirect
from .models import emp
from .forms import EmpForm

#for class based view
from django.views.generic import ListView
from django.views.generic import DetailView

#function based view
def emp_create(request):

    if request.method == "POST":
        form = EmpForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = EmpForm()

    return render(
        request,
        'emp_add.html',
        {'form' : form}
    )    

#class based view - 
class EmployeeListView(ListView):
    model = emp
    template_name = 'emp_list.html'
    context_object_name = 'emp'

class EmployeeDetailView(DetailView):
    model = emp
    template_name = 'emp_detail.html'
from django.urls import path
from .views import (
    emp_create,
    EmployeeListView,
    EmployeeDetailView,
)

urlpatterns = [
    path(
        'add/',
        emp_create,
        name='emp_add',
    ),
    path(
        '',
            EmployeeListView.as_view(),
        name='emp_list',
    ),
    path(
        '<int:pk>/',
        EmployeeDetailView.as_view(),
        name='emp_detail',
    ),
]
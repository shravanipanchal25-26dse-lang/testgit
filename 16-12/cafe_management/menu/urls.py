from django.urls import path
from . import views

urlpatterns = [
    path("", views.menu_list, name="menu_list"),
    path("dish/add/", views.dish_create, name="dish_create"),
    path("dish/<int:pk>/edit/", views.dish_update, name="dish_update"),
    path("dish/<int:pk>/delete/", views.dish_delete, name="dish_delete"),
]

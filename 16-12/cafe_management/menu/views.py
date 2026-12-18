from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import DishForm
from .models import Dish

def menu_list(request):
    dishes = Dish.objects.all()
    query = request.GET.get("q", "").strip()
    category = request.GET.get("category", "").strip()
    availability = request.GET.get("availability", "").strip()

    if query:
        dishes = dishes.filter(Q(name__icontains=query) | Q(description__icontains=query))
    if category in [Dish.Category.VEG, Dish.Category.NON_VEG]:
        dishes = dishes.filter(category=category)
    if availability == "available":
        dishes = dishes.filter(is_available=True)
    elif availability == "unavailable":
        dishes = dishes.filter(is_available=False)

    return render(request, "menu/menu_list.html", {
        "dishes": dishes,
        "query": query,
        "selected_category": category,
        "selected_availability": availability,
        "total_count": Dish.objects.count(),
    })

def dish_create(request):
    if request.method == "POST":
        form = DishForm(request.POST)
        if form.is_valid():
            dish = form.save()
            messages.success(request, f'"{dish.name}" was added to the menu.')
            return redirect("menu_list")
    else:
        form = DishForm()
    return render(request, "menu/dish_form.html", {"form": form, "page_title": "Add a dish"})

def dish_update(request, pk):
    dish = get_object_or_404(Dish, pk=pk)
    if request.method == "POST":
        form = DishForm(request.POST, instance=dish)
        if form.is_valid():
            form.save()
            messages.success(request, f'"{dish.name}" was updated.')
            return redirect("menu_list")
    else:
        form = DishForm(instance=dish)
    return render(request, "menu/dish_form.html", {"form": form, "page_title": "Edit dish"})

def dish_delete(request, pk):
    dish = get_object_or_404(Dish, pk=pk)
    if request.method == "POST":
        name = dish.name
        dish.delete()
        messages.success(request, f'"{name}" was deleted from the menu.')
        return redirect("menu_list")
    return render(request, "menu/dish_confirm_delete.html", {"dish": dish})

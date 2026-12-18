from django.shortcuts import render, redirect, get_object_or_404
from django.core.management import call_command
from django.db import connection
from .models import MenuItem


def ensure_tables():
    if "menu_menuitem" not in connection.introspection.table_names():
        call_command("migrate", interactive=False, verbosity=0)


def menu_list(request):
    ensure_tables()
    items = MenuItem.objects.all()
    return render(request, "menu/menu_list.html", {"items": items})


def item_create(request):
    ensure_tables()
    if request.method == "POST":
        MenuItem.objects.create(
            name=request.POST.get("name"),
            category=request.POST.get("category"),
            price=request.POST.get("price"),
            available=request.POST.get("available") == "on",
        )
        return redirect("menu_list")
    return render(request, "menu/item_form.html")


def item_update(request, pk):
    ensure_tables()
    item = get_object_or_404(MenuItem, pk=pk)
    if request.method == "POST":
        item.name = request.POST.get("name")
        item.category = request.POST.get("category")
        item.price = request.POST.get("price")
        item.available = request.POST.get("available") == "on"
        item.save()
        return redirect("menu_list")
    return render(request, "menu/item_form.html", {"item": item})


def item_delete(request, pk):
    ensure_tables()
    item = get_object_or_404(MenuItem, pk=pk)
    if request.method == "POST":
        item.delete()
        return redirect("menu_list")
    return render(request, "menu/item_confirm_delete.html", {"item": item})

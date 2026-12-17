from django. urls import reverse_lazy

from django. views.generic import (
ListView,
CreateView,
UpdateView,
DeleteView
)

from .models import Books
class BookListView(ListView) :

    model = Books
    template_name = "book/book_list.html"
    context_object_name = "books"

class BookCreateView(CreateView) :

    model = Books
    fields = [
    'name',
    'author',
    'genre',
    'price']
    
    template_name = 'book/book_form.html'

    success_url = reverse_lazy('book_list')

class BookUpdateView(UpdateView):

    model = Books

    fields = [
       'name',
       'author',
       'genre',
       'price']
    
    success_url = reverse_lazy('book_list')

class BookDeleteView(DeleteView):

    model = Books

    template_name ='book/book_form.html'

    success_url = reverse_lazy('book_list')

    template_name ='book/book_delete.html'
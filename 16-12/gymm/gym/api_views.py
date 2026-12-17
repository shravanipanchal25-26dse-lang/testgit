from rest_framework import viewsets
from .models import Books
from .serializer import GymSerializer

class GymViewSet (viewsets.ModelViewSet):
    queryset = Books.objects.all ()
    serializer_class = GymSerializer
from django.db import models

class Gymmm(models.Model) :

    name = models.CharField(max_length=100)

    author = models.CharField(max_length=100)

    genre = models.CharField(max_length=100)

    price = models.DecimalField(
    max_digits=10,
    decimal_places=2
    )
    
    def _str_(self):
        return self.book_name
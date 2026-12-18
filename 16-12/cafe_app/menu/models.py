from django.db import models


class MenuItem(models.Model):
    CATEGORY_CHOICES = [
        ("Coffee", "Coffee"),
        ("Tea", "Tea"),
        ("Pastry", "Pastry"),
        ("Snack", "Snack"),
    ]

    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default="Coffee")
    price = models.DecimalField(max_digits=6, decimal_places=2)
    available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} (₹{self.price})"

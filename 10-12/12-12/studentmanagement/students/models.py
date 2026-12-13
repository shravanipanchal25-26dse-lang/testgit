from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=100)

    def _str_(self):
        return self. name

class students(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    age = models. IntegerField()
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE
    )
    
    def _str_(self):
        return self.name
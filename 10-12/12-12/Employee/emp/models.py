from django.db import models

class Department(models.Model):
    dept_name = models.CharField(max_length=100)

    def _str_(self):
        return self. name

class emp(models.Model):
    emp_name = models.CharField(max_length=100)
    emp_salary = models. IntegerField()
    emp_experience = models. IntegerField()
    department  = models.ForeignKey(
        Department,
        on_delete=models.CASCADE
    )
    
    def _str_(self):
        return self.emp_name
from django.db import models

class Empoly(models.Model):
    first_name=models.CharField(max_length=200)
    last_name=models.CharField(max_length=200)
    age=models.CharField(max_length=40)
    monthly_salary=models.CharField(max_length=30)

    def __str__(self):
        return f"{self.first_name} | {self.last_name}"
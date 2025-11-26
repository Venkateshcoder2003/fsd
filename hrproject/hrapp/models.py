from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    hired_date = models.DateField()
    job_title = models.CharField(max_length=100)
    salary = models.IntegerField()

    def __str__(self):
        return self.name


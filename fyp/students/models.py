from django.db import models

class FinalYearStudent(models.Model):
    usn = models.CharField(max_length=20)
    name = models.CharField(max_length=100)
    company = models.CharField(max_length=100)

    def __str__(self):
        return self.name

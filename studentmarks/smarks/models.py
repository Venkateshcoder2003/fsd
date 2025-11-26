from django.db import models

class Student(models.Model):
    usn = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=100)
    subject_code = models.CharField(max_length=10)
    cie_marks = models.IntegerField()

    def __str__(self):
        return f"{self.usn} - {self.name}"

class Subject(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
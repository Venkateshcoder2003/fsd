from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    usn = models.CharField(max_length=20, unique=True)
    semester = models.IntegerField()
    exam_fee = models.IntegerField(default=0)

    def __str__(self):
        return self.name

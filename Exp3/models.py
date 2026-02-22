from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_no = models.IntegerField()
    subject = models.CharField(max_length=100)
    marks = models.IntegerField()

    def __str__(self):
        return self.name


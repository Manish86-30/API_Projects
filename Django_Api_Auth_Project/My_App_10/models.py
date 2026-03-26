from django.db import models


class Student(models.Model):
    Name = models.CharField(max_length=100)
    Roll = models.IntegerField(unique=True)
    City = models.CharField(max_length=100)
    Passby = models.CharField(max_length=100)
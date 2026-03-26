from django.db import models


class Employee(models.Model):
    First_Name = models.CharField(max_length=100)
    Last_Name = models.CharField(max_length=100)
    Email = models.EmailField(unique=True)
    Phone = models.CharField(max_length=15)
    Department = models.CharField(max_length=100)
    Designation = models.CharField(max_length=100)
    Salary = models.DecimalField(max_digits=10, decimal_places=2)
    date_joined = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)
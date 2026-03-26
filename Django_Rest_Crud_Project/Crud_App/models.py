from django.db import models


class Students(models.Model):
    First_Name = models.CharField(max_length=100)
    Last_Name = models.CharField(max_length=100)
    Roll = models.IntegerField()
    Email = models.EmailField()
    Address = models.CharField(max_length=100)


    def __str__(self):
        return self.First_Name
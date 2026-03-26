from django.contrib import admin
from .models import *


class Studentadmin(admin.ModelAdmin):
    list_display = ('id', 'First_Name', 'Last_Name', 'Roll', 'Email', 'Address')


admin.site.register(Students, Studentadmin)
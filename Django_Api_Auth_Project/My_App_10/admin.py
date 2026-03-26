from django.contrib import admin
from .models import Student



@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('Name', 'Roll', 'City', 'Passby')
    search_fields = ('Name', 'City')
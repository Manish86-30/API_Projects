from django.contrib import admin
from .models import Employee

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['id', 'First_Name', 'Last_Name', 'Email', 'Phone', 'Department', 'Salary', 'date_joined', 'created_at']
from django.contrib import admin
from .models import Book



admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'author', 'publish_date']
    search_fields = ['id', 'author']
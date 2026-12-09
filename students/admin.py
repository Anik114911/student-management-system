from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("name", "roll_number", "email", "department", "cgpa", "created_at")
    search_fields = ("name", "roll_number", "email", "department")
    list_filter = ("department",)
    ordering = ("roll_number",)

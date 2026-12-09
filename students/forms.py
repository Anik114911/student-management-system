from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "roll_number", "email", "department", "cgpa"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "e.g. Alex Johnson"}),
            "roll_number": forms.TextInput(attrs={"class": "form-control", "placeholder": "e.g. CSE-2026-001"}),
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "student@example.com"}),
            "department": forms.TextInput(attrs={"class": "form-control", "placeholder": "e.g. Computer Science"}),
            "cgpa": forms.NumberInput(attrs={"class": "form-control", "placeholder": "0.00 – 4.00", "step": "0.01", "min": "0", "max": "4"}),
        }

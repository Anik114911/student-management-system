from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=120)
    roll_number = models.CharField(max_length=30, unique=True)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=100)
    cgpa = models.DecimalField(
        max_digits=4,
        decimal_places=2,
        validators=[MinValueValidator(0), MaxValueValidator(4)],
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["roll_number"]

    def __str__(self):
        return f"{self.name} ({self.roll_number})"

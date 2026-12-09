from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import StudentForm
from .models import Student

def student_list(request):
    students = Student.objects.all()
    query = request.GET.get("q", "").strip()
    department = request.GET.get("department", "").strip()

    if query:
        students = students.filter(
            Q(name__icontains=query)
            | Q(roll_number__icontains=query)
            | Q(email__icontains=query)
        )
    if department:
        students = students.filter(department__iexact=department)

    departments = Student.objects.order_by("department").values_list(
        "department", flat=True
    ).distinct()

    return render(request, "students/student_list.html", {
        "students": students,
        "query": query,
        "selected_department": department,
        "departments": departments,
    })

def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save()
            messages.success(request, f"{student.name} was added successfully.")
            return redirect("student_list")
    else:
        form = StudentForm()
    return render(request, "students/student_form.html", {
        "form": form,
        "page_title": "Add student",
        "submit_label": "Create student",
    })

def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, f"{student.name}'s details were updated.")
            return redirect("student_list")
    else:
        form = StudentForm(instance=student)
    return render(request, "students/student_form.html", {
        "form": form,
        "page_title": "Edit student",
        "submit_label": "Save changes",
        "student": student,
    })

def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        name = student.name
        student.delete()
        messages.success(request, f"{name} was deleted.")
        return redirect("student_list")
    return render(request, "students/student_confirm_delete.html", {
        "student": student,
    })

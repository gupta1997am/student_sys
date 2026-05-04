from django.shortcuts import render, redirect
from .models import Students
from django.http import HttpResponse, HttpRequest
from django.db.models import QuerySet

# Home Page
def home(request : HttpRequest):
    return render(request, 'home.html')

# CREATE PAGE
def add_student(request : HttpRequest):
    if request.method == "POST":
        name : str = request.POST.get('name')
        email : str = request.POST.get('email')
        course_name : str = request.POST.get('course_name')
        marks : str = request.POST.get('marks')

        Students.objects.create(name=name, email=email, course_name=course_name, marks=marks)
        return redirect('student_list')

    return render(request, 'add_student.html')


# RETRIEVE PAGE
def student_list(request):
    students : QuerySet = Students.objects.all()
    return render(request, 'student_list.html', {'students': students})
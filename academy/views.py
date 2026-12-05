from django.shortcuts import render
from .models import Course, Teacher

def home_view(request):
    courses = Course.objects.all()
    return render(request, 'home.html', {'kurslar':courses})

def teachers_list(request):
    teachers = Teacher.objects.all()
    return render(request, 'teachers.html', {'oqituvchilar':teachers})
from django.shortcuts import render
from .models import Student

def student_profile(request):
    student = Student.objects.first()
    return render(request, 'Profile.html', {'student': student})

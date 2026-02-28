from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import Student

def index(request):
    students = Student.objects.prefetch_related('note_set').all()
    return render(request, 'index.html', {
        'students': students
    })
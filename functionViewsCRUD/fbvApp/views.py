from django.shortcuts import render
from fbvApp.forms import StudentForm
from fbvApp.models import Student

# Create your views here.
def getStudentDetails(request):
    students = Student.objects.all()
    return render(request,'fbvApp/index.html',{'students':students})


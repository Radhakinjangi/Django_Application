from django.shortcuts import render
from django.views.generic import ListView,DetailView,CreateView
from cbvApp.models import Student

# Create your views here.
class StudentListView(ListView):
    model = Student
    template_name="cbvApp/student_list.html"
    context_object_name = "student_list"
    
class StudentDetailView(DetailView):
    model = Student
    template_name="cbvApp/studentDetails.html"
    context_object_name = "student"

class StudentCreateView(CreateView):
    model = Student
    template_name = "/cbvApp/student_form.html"



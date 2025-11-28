from django.shortcuts import render
from modelFormsApp.models import Project
from modelFormsApp.forms import ProjectForm

# Create your views here.
def index(request):
    
    return render(request,'modelFormsApp/index.html')

def listProjects(request):
    ProjectList= Project.objects.all()
    return render(request,'modelFormsApp/listProjects.html',{'projects':ProjectList})

def addProject(request):
    form = ProjectForm()
    if request.method == "POST":
        form = ProjectForm(request.POST)
        if form.is_valid():
            form.save()
            print("success")
            return index(request)
        else:
            print("errors")
        

    return render(request,'modelFormsApp/addProject.html',{'form':form})
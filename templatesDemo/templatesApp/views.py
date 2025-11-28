from django.shortcuts import render


# Create your views here.
def renderTemplate(request):
    myDict = {"name":"radhika"}
    return render(request,'templatesApp/firstTemplate.html',myDict)

def renderEmployee(request):
    myDict = {"id":1,"name":"Siddu","salary":800000}
    return render(request,'templatesApp/employeeTemplate.html',myDict)
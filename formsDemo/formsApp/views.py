from django.shortcuts import render
from . import forms

# Create your views here.
def userRegistrationView(request):
    # form = forms.UserRegistrationForm()
    if request.method == "POST":
        form = forms.UserRegistrationForm(request.POST)
        if form.is_valid():
            print("form valid")
            print("name:",form.cleaned_data["Name"])
            print("email :",form.cleaned_data["Email"])
            print("password :",form.cleaned_data["Password"])
            print("gender :",form.cleaned_data["Gender"])
        form_dict = {'form':form}
    return render(request,'formsApp/UserRegistration.html',form_dict)


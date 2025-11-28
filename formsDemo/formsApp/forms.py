from django import forms
from django.core import validators

class UserRegistrationForm(forms.Form):
    GENDER = ('male','MALE'),('female','FEMALE')
    Name=forms.CharField(required=False,validators=[validators.MinLengthValidator(5),validators.MaxLengthValidator(10)])
    Email=forms.EmailField()
    Password=forms.CharField(widget=forms.PasswordInput)
    Gender = forms.CharField(widget=forms.Select(choices=GENDER))
    SSn = forms.IntegerField()

#custom validation  
'''  
    def clean(self):
        user_cleaned_data = super().clean()
        inputName = user_cleaned_data["Name"]
        inputEmail= user_cleaned_data["Email"]

        if len(inputName)>20:
            raise forms.ValidationError('Max length of Name is 20 characters')
        
        if inputEmail.find('@')== -1:
            raise forms.ValidationError('email should contain @')



    def clean_Name(self):
        input_Name = self.cleaned_data["Name"]
        if len(input_Name)>20:
            raise forms.ValidationError('Max length of Name is 20 characters')
        return input_Name
    
    def clean_Email(self):
        input_email = self.cleaned_data["Email"]
        if input_email.find('@')== -1:
            raise forms.ValidationError('email should contain @')
        return input_email

'''

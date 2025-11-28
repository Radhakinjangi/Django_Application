from django.shortcuts import render,redirect
from clinicalsApp.models import Patient,clinicalData
from django.views.generic import ListView,CreateView,UpdateView,DeleteView
from django.urls import reverse_lazy
from clinicalsApp.forms import clinicalDataForm,PatientForm
# Create your views here.

class PatientListView(ListView):
    model = Patient
    # template_name='clinicalApp/patient_list.html'
    # context_object_name='patient_list'

class PatientCreateView(CreateView):
    model = Patient
    success_url= reverse_lazy('index')
    fields = ('firstName','lastName','age')

class PatientUpdateView(UpdateView):
    model = Patient
    success_url= reverse_lazy('index')
    fields = ('firstName','lastName','age')

class PatientDeleteView(DeleteView):
    model = Patient
    success_url= reverse_lazy('index')

def addClinicalData(request,**kwargs):
    form = clinicalDataForm()
    patient = Patient.objects.get(id=kwargs['pk'])
    if request.method == 'POST':
        form = clinicalDataForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect('/')
            # clinicalData = form.save(commit=False)
            # clinicalData.patient = patient
            # clinicalData.save()
            # return render(request,'clinicalsApp/patient_list.html')
    return render(request,'clinicalsApp/clinicaldata_form.html',{'form':form,'patient':patient})

def analyze(request,**kwargs):
    data = clinicalData.objects.filter(patient_id=kwargs['pk'])
    response_data=[]
    for d in data:
        if d.componentName == 'hw':
            heightAndWeight = d.componentValue.split('/')
            if len(heightAndWeight)>1:
                height = float(heightAndWeight[0])*0.4536    #feettoMeters
                weight = float(heightAndWeight[1])
                bmi = (weight/(height*height))
                bmiEntry=clinicalData()
                bmiEntry.componentName='BMI'
                bmiEntry.componentValue=bmi
                response_data.append(bmiEntry)
        response_data.append(d)
    print(52,response_data)

    return render(request,'clinicalsApp/generateReport.html',{'data':response_data})
    
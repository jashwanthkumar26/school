from django.shortcuts import render
from django.http import HttpResponse
from admissions.models import Admission
from admissions.forms import admissions
def home(request):
    data = Admission.objects.all()
    res= render(request, 'home.html', {'data': data})
    return res
def addentry(request):
    add_form = admissions()

    if request.method == 'POST':
        print(request.POST)  # Shows submitted data

        result = admissions(request.POST)

        if result.is_valid():
            print("Form is valid")

            id = result.cleaned_data['id']
            stu_name = result.cleaned_data['stu_name']
            stu_fname = result.cleaned_data['stu_fname']
            stu_age = result.cleaned_data['stu_age']
            stu_dob = result.cleaned_data['stu_dob']
            stu_email = result.cleaned_data['stu_email']

            result = Admission(
            id=id,
            stu_name=stu_name,
            stu_fname=stu_fname,
            stu_age=stu_age,
            stu_dob=stu_dob,
            stu_email=stu_email,
            )
            result.save()

    return render(request, "addentry.html", {"add_form": add_form})
def products(request):
    #return HttpResponse("<h1>Products function</h1>")
    return render(request,'products.html',{})
def services(request):
    #return HttpResponse("<h1>Services function</h1>")
    return render(request,'services.html',{})
def login(request):
    return render(request,'login.html',{})
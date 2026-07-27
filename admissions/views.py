from django.shortcuts import render
from admissions.models import Admission

def home(request):
    data = Admission.objects.all()
    res= render(request, 'home.html', {'data': data})
    return res
def products(request):
    #return HttpResponse("<h1>Products function</h1>")
    return render(request,'products.html',{})
def services(request):
    #return HttpResponse("<h1>Services function</h1>")
    return render(request,'services.html',{})
def login(request):
    return render(request,'login.html',{})
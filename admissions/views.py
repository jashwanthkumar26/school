from django.shortcuts import render
from django.http import HttpResponse
def home(request):
    return render(request,'home.html',{})
def products(request):
    #return HttpResponse("<h1>Products function</h1>")
    return render(request,'products.html',{})
def services(request):
    #return HttpResponse("<h1>Services function</h1>")
    return render(request,'services.html',{})
def login(request):
    return render(request,'login.html',{})
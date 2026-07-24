from django.shortcuts import render
from django.http import HttpResponse
def transport(request):
    #return HttpResponse("<h1>transport</h1>")
    return render(request,'transport.html',{})
# Create your views here.

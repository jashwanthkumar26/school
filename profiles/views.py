from django.shortcuts import render
from django.http import HttpResponse
def profiles(request):
    #return HttpResponse("<h1>profiles</h1>")
    return render(request,'profiles.html',{})

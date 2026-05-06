from django.shortcuts import render
from django.http import HttpResponse
    
def Hyderabad(request) :
    return render(request,"index.html")
    
def Warangal(request) :
    response = "<h1> Welcome to Warangal</h1>"
    return HttpResponse(response)

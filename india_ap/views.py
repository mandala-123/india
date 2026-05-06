from django.shortcuts import render
from django.http import HttpResponse

def chittor(request) :
    user_name = "Tony"
    age=45
    context={
        "name":user_name,
        "age":age
    }

    response = "<h1> Welcome to chittor</h1>"
    return render(request,"chittor.html",context)

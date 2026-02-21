from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.
def home(request):
    user_list = ["Alex", "Mark", "Ivan"]
    isAdmin = True
    context = {
        "users" : user_list,
        "isAdmin" : isAdmin 
    }
    return render(request, "home.html", context)




def hello(request, name ):
    name = name.upper()
    context = {"name" : name}
    return render(request, "hello.html", context )


def helloid (request, id):
    return HttpResponse(f"Hello{id}!!!")
from django.shortcuts import render

# Create your views here.

# fonction show

def dashboard(request) :

    return render(request,"dashboard.html")
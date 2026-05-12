from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, "index.html")

def dashboardPage(request):
    return render(request,"dashboardPage.html")

def stockPage(request):
    return render(request,"stockPage.html")

def salesPage(request):
    return render(request,"salesPage.html")

def reportsPage(request):
    return render(request,"reportsPage.html")


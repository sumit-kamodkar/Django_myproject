from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

def Home(request):
    msg = "Welcome to the Home Page"
    return render(request, 'core/home.html', {"msg": msg})

def About(request):
    emp = {
        "empId": 12345,
        "empName": "Sumit Kamodkar",
        "empSkill": "Python, JavaScript, React, Django"
    }
    return render(request, 'core/about.html', emp)

def Service(request):
    services = [
        "Web Development using Django",
        "REST API Development",
        "Frontend with Bootstrap",
        "React Integration"
    ]
    return render(request, 'core/service.html', {"services": services})

def Contact(request):
    contact = {
        "phone": "9668955296",
        "email": "sumitkamodkar@gmail.com",
        "linkedin": "https://www.linkedin.com/in/sumit-kamodkar"
    }
    return render(request, 'core/contact.html', contact)
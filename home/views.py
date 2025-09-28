from django.shortcuts import render

# Create your viefrom django.shortcuts import render
from django.http import HttpResponse

def home(request):
    # Plain text (for now)
    # return HttpResponse("Welcome to SCR System Homepage!")

    # Or render template
    return render(request, "home/index.html")

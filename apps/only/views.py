
from django.shortcuts import render
from apps.only.models import Settings

def index(request):
    settings = Settings.objects.latest("id")   
    return render(request, 'index.html', locals)

def about(request):
    settings = Settings.objects.latest("id")
    return render(request, 'about.html',locals)


# Create your views here.

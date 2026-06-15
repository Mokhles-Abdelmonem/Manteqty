from django.shortcuts import render
from services.models import Service, Category


def home(request):
    services = Service.objects.all()
    return render(request, 'home.html', {'services':services})

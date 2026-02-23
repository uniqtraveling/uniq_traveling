from django.shortcuts import render
from .models import Destination

def index(request):
    destinations = Destination.objects.all()
    return render(request, 'destinations/index.html', {'destinations': destinations})from django.shortcuts import render

# Create your views here.

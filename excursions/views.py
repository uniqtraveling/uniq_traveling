from django.shortcuts import render
from .models import Excursion

def excursion_list(request):
    excursions = Excursion.objects.all()
    return render(request, 'excursions/excursion_list.html', {'excursions': excursions})from django.shortcuts import render

# Create your views here.

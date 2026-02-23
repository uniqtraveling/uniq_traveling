from django.shortcuts import render

def home(requete):
    return render(requete, 'home.html')

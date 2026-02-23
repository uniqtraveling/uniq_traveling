from django.urls import path
from . import views

app_name = 'excursions'

urlpatterns = [
    path('', views.excursion_list, name='excursion_list'),
]

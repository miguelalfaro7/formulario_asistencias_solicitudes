from django.urls import path
from . import views

urlpatterns = [
    path('', views.solicitud_form, name='solicitud_form'),
]
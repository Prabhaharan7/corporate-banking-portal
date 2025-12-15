from django.urls import path
from . import views


urlpatterns = [
path('', views.forex_dashboard, name='forex_dashboard'),
]
# bankportal/urls.py
from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

def root_redirect(request):
    # Redirect root URL to the forex dashboard
    return redirect('forex_dashboard')

urlpatterns = [
    path('', root_redirect, name='root_redirect'),
    path('admin/', admin.site.urls),
    path('forex/', include('forex.urls')),   # include urls from forex app
]

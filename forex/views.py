from django.shortcuts import render
from .models import ForexRate

def forex_dashboard(request):
    rates = ForexRate.objects.all()
    return render(request, 'forex/dashboard.html', {'rates': rates})

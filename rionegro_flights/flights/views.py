from django.shortcuts import render, redirect
from .models import Flight
from .forms import FlightForm

def home(request):
    return render(request, 'flights/home.html')

def register_flight(request):
    if request.method == 'POST':
        form = FlightForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list_flights')
    else:
        form = FlightForm()
    return render(request, 'flights/register_flight.html', {'form': form})

def list_flights(request):
    flights = Flight.objects.all().order_by('price') 
    return render(request, 'flights/list_flights.html', {'flights': flights})

def statistics(request):
    national_flights = Flight.objects.filter(flight_type='National')
    international_flights = Flight.objects.filter(flight_type='International')
    average_price_national = national_flights.aggregate(Avg('price'))['price__avg'] if national_flights.exists() else 0
    context = {
        'count_national': national_flights.count(),
        'count_international': international_flights.count(),
        'average_price_national': average_price_national,
    }
    return render(request, 'flights/statistics.html', context)
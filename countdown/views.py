from django.shortcuts import render
from django.utils import timezone

from .models import Event
# Create your views here.

def index(request):
    event = Event.objects.first()
    
    if event:
        time_remaining = event.event_data - timezone.now()
        days = time_remaining.days
        hours = time_remaining.seconds // 3600
        minutes = (time_remaining.seconds % 3600) // 60
        seconds = time_remaining.seconds % 60
        
        data = {
            "name":event.name,
            "days": days,
            "hours":hours,
            "minutes": minutes,
            "second": seconds
        }
    
    else:
        data = {
            "name": "No Event",
            "day": 0,
            "hours":0,
            "minutes": 0,
            "seconds": 0
        }
    
    return render(request, "index.html", {"data": data})
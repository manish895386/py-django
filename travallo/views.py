from django.shortcuts import render
from .models import Destination

# Create your views here.
def index(request):
    # dest1 = Destination()
    # dest1.name = 'Mumbai'   
    # dest1.desc = 'The city that never sleeps'
    # dest1.price = 700
    # dest1.offer = True
    # dest1.img = 'destination_1.jpg'
    # dest2 = Destination()
    # dest2.name = 'Goa'
    # dest2.desc = 'The city that never sleeps'
    # dest2.price = 650
    # dest2.offer = False
    # dest2.img = 'destination_2.jpg'
    # dest3 = Destination()
    # dest3.name = 'Kerala'
    # dest3.desc = 'The city that never sleeps'       
    # dest3.price = 800
    # dest3.offer = True
    # dest3.img = 'destination_3.jpg'

    dests = Destination.objects.all()
    return render(request, 'index.html', {'dests': dests})

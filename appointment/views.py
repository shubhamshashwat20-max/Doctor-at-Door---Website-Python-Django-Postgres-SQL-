from django.shortcuts import render
from django.http import HttpResponse
from .models import patient

# Create your views here.
def appointment(request):
    pid= patient.objects.all()

    return render(request,"book-appointment.html",{"data":pid})


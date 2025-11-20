from django.shortcuts import render
from django.http import HttpResponse
from .models import appoint,detail

# Create your views here.
def index1(request):
    app=appoint.objects.all()

    return render(request,"index.html",{"data":app})

def search(request):
    query=request.POST['query']
    data=appoint.objects.filter(name__icontains=query)
    return render(request,'course.html',{'app':data})


def appointment(request):
    return render (request,'book-appointment.html')
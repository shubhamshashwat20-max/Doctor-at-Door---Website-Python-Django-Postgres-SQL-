from django.shortcuts import render,redirect
from django.contrib.auth.models import User,auth
from django.contrib import messages

# Create your views here.

def registration(request):
   if(request.method=="POST"):#checking method of rgister and browser rquest
        first_name=request.POST['first_name']
        email=request.POST['email']
        username=request.POST['username']
        password=request.POST['password']
        confirmpassword=request.POST['confirmpassword']
        if(password==confirmpassword):
            if User.objects.filter(username=username).exists():
                messages.info(request,"username taken")
                return redirect("registration")
            elif User.objects.filter(email=email).exists():
                messages.info(request,"email taken")
                return redirect("registration")
            else:
                user=User.objects.create_user(username=username,first_name=first_name,password=password,email=email)# creating user in data base
                user.save() #saving in database
                messages.info(request,"user created sucessfully")
                return redirect ('index')
                
                
        else:
            messages.info(request,"not matching")
            return redirect('registration') 
        return redirect('index')   
   else:
       return render(request,"register.html")

def login(request):
    if(request.method=="POST"):

        username=request.POST['username']
        password=request.POST['password']
        

        user=auth.authenticate(username=username,password=password)
        if user != None:
            auth.login(request,user)
            return redirect('index')
        else:
              messages.info(request,"not matching")
              return redirect('login')
            


    else:
        return render(request,"login.html")
def logout(request):
    auth.logout(request)
    return redirect('index')   
    

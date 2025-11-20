from .import views
from django.urls import path

urlpatterns = [path("",views.hospital,name="hospital")]
from .import views
from django.urls import path

urlpatterns = [
    path("",views.index1,name="index"),
    path("search", views.search, name="search"),
    path("appointment", views.appointment, name="appoint"),

]
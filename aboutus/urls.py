from .import views
from django.urls import path,include,re_path

urlpatterns = [path("aboutus",views.aboutus,name="aboutus")]
from .import views
from django.urls import path,include,re_path


urlpatterns = [path("",views.about,name="about")]
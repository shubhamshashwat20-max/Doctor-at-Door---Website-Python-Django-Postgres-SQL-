from django.db import models

# Create your models here.
class appoint(models.Model):
    id=models.AutoField(primary_key=True)
    name=models.TextField(max_length=100)
    desc=models.TextField()
    img=models.ImageField(upload_to="pics")

class detail(models.Model):
    id=models.AutoField(primary_key=True)
    img=models.ImageField(upload_to="pics")
    date=models.DateField(max_length=50)
    name=models.CharField(max_length=100)
    slog=models.CharField(max_length=100)
    desc=models.TextField()
   

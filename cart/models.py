from django.db import models

# Create your models here.
class detail(models.Model):
    id=models.AutoField(primary_key=True)
    
    date=models.DateField(max_length=50)
    name=models.CharField(max_length=100)
    slog=models.CharField(max_length=100)
    desc=models.TextField()
   
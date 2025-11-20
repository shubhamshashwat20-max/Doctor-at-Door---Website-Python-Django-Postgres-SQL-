from django.db import models

# Create your models here.
class patient(models.Model):
    id=models.AutoField(primary_key=True)
    name=models.TextField(max_length=100)
    prob=models.TextField()
    date=models.DateField()
    time=models.DateTimeField()
    cate=models.CharField(max_length=100)


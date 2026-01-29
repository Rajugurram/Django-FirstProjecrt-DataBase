from django.db import models

# Create your models here.
class employee(models.Model):
    EmpId=models.IntergerField(max_length=10,primary_key=True)
    name=models.CharField(max_length=100)
    dept=models.CharField(max_length=20)
    salary=models.IntegerField(max_length=20)
    
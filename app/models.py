from django.db import models

# Create your models here.
class Student(models.Model):
    stid=models.IntegerField()
    stname=models.CharField()
    stage=models.IntegerField()
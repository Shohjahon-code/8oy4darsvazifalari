from django.db import models

# Create your models here.
from django.db import models

# Create your models here.


class Car(models.Model):
    name = models.CharField(max_length=100)
    color = models.CharField(max_length=100)
    is_completed = models.BooleanField()



class Category(models.Model):
    name = models.CharField(max_length=100)
    kind = models.CharField(max_length=200)
    made_in = models.IntegerField()

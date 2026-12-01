from django.db import models

# Create your models here.
class MenuItems(models.Model):
    name = models.CharField(max_length=255)
    price = models.IntegerField()

# Reservation model
class Reservation (models.Model):
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    guest_count = models.IntegerField()
    resevation_time = models.DateField(auto_now=True)
    comments = models.CharField(max_length=1000)
from django.db import models

class Shipment(models.Model):
    date = models.DateField()
    product = models.CharField(max_length=100)
    quantity = models.IntegerField()
    destination = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.product} to {self.destination} on {self.date}"

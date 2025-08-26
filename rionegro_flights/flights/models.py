from django.db import models

class Flight(models.Model):
    FLIGHT_TYPE_CHOICES = [
        ('National', 'National'),
        ('International', 'International'),
    ]

    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    flight_type = models.CharField(max_length=15, choices=FLIGHT_TYPE_CHOICES)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.name} ({self.flight_type})"
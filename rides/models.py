from django.db import models
from user.models import User
# Create your models here.

class Ride(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True)
    rider = models.CharField(max_length=20)
    driver = models.CharField(max_length=20)
    pickup_location = models.CharField(max_length=30)
    dropoff_location = models.CharField(max_length=30)
    status_choices = [
        ("requested", "Requested"),
        ("accepted", "Accepted"),
        ("in_progress", "In Progress"),
        ("completed", "Completed"),
        ("cancelled", "Cancelled"),
    ]
    status = models.CharField(max_length=20, choices=status_choices)
    fare = models.DecimalField(max_digits=7, decimal_places=2)
    requested_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.rider_name} - {self.pickup_location} → {self.dropoff_location}"

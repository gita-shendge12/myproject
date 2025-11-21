from django.db import models

class Appointment(models.Model):
    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=10)
    address = models.TextField()
    datetime = models.DateTimeField()

    STATUS = (
        ("Pending", "Pending"),
        ("Approved", "Approved"),
    )
    status = models.CharField(max_length=10, choices=STATUS, default="Pending")

    def __str__(self):
        return self.name

from django.db import models
from django.contrib.auth.models import User

class Ticket(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    source = models.CharField(max_length=50)
    destination = models.CharField(max_length=50)
    date = models.DateField()
    price = models.IntegerField()

    def __str__(self):
        return f"{self.user.username} - {self.source} to {self.destination}"

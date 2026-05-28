from django.db import models

class Donation(models.Model):

    donor_name = models.CharField(max_length=100)

    email = models.EmailField()

    amount = models.IntegerField()

    message = models.TextField()

    def __str__(self):
        return self.donor_name
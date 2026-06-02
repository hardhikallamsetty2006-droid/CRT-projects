from django.db import models
from django.contrib.auth.models import User
from startups.models import Startup

class InvestmentRequest(models.Model):

    investor = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    startup = models.ForeignKey(
        Startup,
        on_delete=models.CASCADE
    )

    message = models.TextField()

    status = models.CharField(
        max_length=20,
        default='Pending'
    )
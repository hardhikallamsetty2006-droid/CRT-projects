from django.db import models

class Founder(models.Model):
    name = models.CharField(max_length=100)
    mobileno = models.CharField(max_length=100)
    profile_photo = models.ImageField(upload_to='profiles/')

    
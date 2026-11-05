from django.db import models

class Usuarios(models.Model):
    username = models.CharField(max_length=100, null=False, blank=False)

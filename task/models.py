from django.db import models


class Manager(models.Model):
    user = models.CharField(max_length=100)
    project = models.CharField(max_length=100)
    price = models.IntegerField()
    priority = models.IntegerField()
    status = models.CharField(max_length=10)
    def __str__(self):
        return self.user

from django.db import models


class Post(models.Model):
    title = models.CharField(max_length=255)
    gender = models.BooleanField()
    sale = models.IntegerField()
    price = models.FloatField()
    size = models.CharField()
    class Meta:
        ...
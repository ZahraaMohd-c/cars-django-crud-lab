from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.


class Owner(models.Model):
    name = models.CharField(max_length=80)
    age= models.PositiveBigIntegerField(null =True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'owner'

class Car(models.Model):
    model = models.CharField(max_length=80)
    model_year = models.PositiveIntegerField(null=True)
    owner = models.ForeignKey(Owner, on_delete=models.CASCADE, related_name='owners')
    class Meta:
        db_table = 'car'

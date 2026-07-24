from django.db import models

class Transport(models.Model):
    route_name=models.CharField(max_length=50)
    distance=models.PositiveIntegerField()
    price=models.PositiveBigIntegerField()
    
    def __str__(self):
        return self.route_name
    def Meta():
        verbose_name="RouteDetail"
        verbose_name_plural="RouteDetails"
# Create your models here.

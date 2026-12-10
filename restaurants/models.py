from django.db import models

# Create your models here.
class Restaurants(models.Model):
    name=models.CharField(max_length=100)
    location=models.CharField(max_length=100)
    is_open=models.BooleanField(default=True)

    def __str__(self):
        return self.name


class MenuItem(models.Model):
    restaurant = models.ForeignKey(
        Restaurants,
        on_delete=models.CASCADE,
        related_name='menu_items'
    )

    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name

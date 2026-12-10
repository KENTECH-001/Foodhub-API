from django.db import models
from django.contrib.auth import get_user_model




User=get_user_model()
# Create your models here.

class UserProfile(models.Model):
    role_choices=[
        ('customer', 'Customer'),
        ('restaurant_owner', 'Restaurant owner'),
        ('delivery_personnel', 'Delivery Personnel'),
        ('administrator', 'Administrator')
    ]
    user=models.OneToOneField(
        User, 
        on_delete=models.CASCADE,
        related_name='profile'
    )
    role=models.CharField(choices=role_choices, default='customer',  max_length=30)

    def __str__(self):
        return self.user.username
    



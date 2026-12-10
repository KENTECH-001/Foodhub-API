from rest_framework import serializers
from .models import Restaurants, MenuItem


class MenuSerializer(serializers.ModelSerializer):
    class meta:
        model=MenuItem
        fields=[
            'id',
            'name',
            'price',
            'is_available'
        ]

class RestaurantSerializer(serializers.ModelSerializer):

    menu_items=MenuSerializer(many=True, read_only=True)

    class Meta:
        model=Restaurants
        fields= [
            'name',
            'location',
            'is_open',
            
        ]



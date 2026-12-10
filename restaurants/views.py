
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from .models import Restaurants
from .serializers import RestaurantSerializer


class RestaurantViewSet(viewsets.ModelViewSet):

    queryset = Restaurants.objects.all()

    serializer_class = RestaurantSerializer

    permission_classes = [IsAuthenticatedOrReadOnly]

    filterset_fields = ['location', 'is_open']

    search_fields = ['location']

    ordering_fields = ['location']

    @action(detail=False, methods=['get'])
    def open_restaurants(self, request):

        restaurants = Restaurants.objects.filter(is_open=True)

        serializer = self.get_serializer(
            restaurants,
            many=True
        )

        return Response(serializer.data)

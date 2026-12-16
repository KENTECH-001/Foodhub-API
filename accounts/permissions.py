from rest_framework.permissions import (
    IsAdminUser,
    IsAuthenticated,
    BasePermission,
    IsAuthenticatedOrReadOnly, 
)

from .models import UserProfile



class IsRestaurantOwner(BasePermission):

    def has_permission(self, request, view):

        if not request.user.is_authenticated:
            return False

        try:
            return request.user.profile.role == 'restaurant_owner'

        except UserProfile.DoesNotExist:
            return False



class IsCustomer(BasePermission):
    def has_permission(self, request, view):

        if not request.user.is_authenticated:
            return False

        try:
            return request.user.profile.role == 'customer'
        
        except UserProfile.DoesNotExist:
            return False



class IsDeliveryPersonnel(BasePermission):
    def has_permission(self, request, view):

        if not request.user.is_authenticated:
            return False

        try:
            return request.user.profile.role == 'delivery_personnel'

        except UserProfile.DoesNotExist:
            return False


class IsAdministrator(BasePermission):
    def has_permission(self, request, view):

        if not request.user.is_authenticated:
            return False

        try:
            return request.user.profile.role == 'administrator'

        except UserProfile.DoesNotExist:
            return False

        
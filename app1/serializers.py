from rest_framework import serializers
from .models import ProductBooking

class ProductBookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductBooking
        fields = '__all__'
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import ProductBooking
from .serializers import ProductBookingSerializer

@api_view(['POST'])
def product_booking(request):
    serializer = ProductBookingSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Booking Successful"})

    return Response(serializer.errors)

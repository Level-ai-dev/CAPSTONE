from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Ride
from .serializers import RideSerializer
from rest_framework.exceptions import ValidationError
from .models import Ride

# Create your views here.

@api_view(['POST'])
def create_ride(request):
    serializer = RideSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Ride created successfully!", "data": serializer.data}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST) 


@api_view(['GET'])
def list_rides(request):
    rides = Ride.objects.all()
    serializer = RideSerializer(rides, many=True)
    return Response({"count": rides.count(), "data": serializer.data}, status=status.HTTP_200_OK)


@api_view(['GET'])
def get_ride(request, pk):
    try:
        ride = Ride.objects.get(pk=pk)
    except Ride.DoesNotExist:
        return Response({"error": "Ride not found"}, status=status.HTTP_404_NOT_FOUND)

    serializer = RideSerializer(ride)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(['PUT'])
def update_ride(request, pk):
    try:
        ride = Ride.objects.get(pk=pk)
    except Ride.DoesNotExist:
        return Response({"error": "Ride not found"}, status=status.HTTP_404_NOT_FOUND)

    serializer = RideSerializer(ride, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Ride updated successfully", "data": serializer.data}, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
def delete_ride(request, pk):
    try:
        ride = Ride.objects.get(pk=pk)
    except Ride.DoesNotExist:
        return Response({"error": "Ride not found"}, status=status.HTTP_404_NOT_FOUND)

    ride.delete()
    return Response({"message": "Ride deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


from django.shortcuts import render
from .models import location, Feed, Item
from rest_framework import generics
from .serializers import locationSerializer, FeedSerializer, ItemSerializer

class locationList(generics.ListCreateAPIView):
    serializer_class = locationSerializer
    queryset = location.objects.all()

class locationDetails(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = locationSerializer
    queryset = location.objects.all()

class FeedList(generics.ListCreateAPIView):
    serializer_class = FeedSerializer

    def get_queryset(self):
        queryset = Feed.objects.all()
        location = self.request.query_params.get('location')
        if location is not None:
            queryset = queryset.filter(FeedLocation = location)
        return queryset
    
class FeedDetails(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = FeedSerializer
    queryset = Feed.objects.all()

class ItemList(generics.ListCreateAPIView):
    serializer_class = ItemSerializer

    def get_queryset(self):
        queryset = Item.objects.all()
        Feed = self.request.query_params.get('Feed')
        if Feed is not None:
            queryset = queryset.filter(ItemLocation=Feed)

        return queryset
    
class ItemDetails(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ItemSerializer
    queryset = Item.objects.all()

# class LocationList(generics.ListCreateAPIView):
#     serializer_class = locationSerializer
#     queryset = location.objects.all()

# class LocationDetails(generics.RetrieveUpdateDestroyAPIView):
#     serializer_class = locationSerializer
#     queryset = location.objects.all()

# class FeedList(generics.ListCreateAPIView):
#     serializer_class = FeedSerializer
#     queryset = Feed.objects.all()
    
# class FeedDetails(generics.RetrieveUpdateDestroyAPIView):
#     serializer_class = locationSerializer
#     queryset = location.objects.all()




from rest_framework import serializers
from .models import location, Feed, Item

class locationSerializer(serializers.Serializer):
    # class Meta:
    #     model = location
    #     fields = ('id', 'locationName')

    id = serializers.IntegerField(read_only = True)
    locationName = serializers.CharField(max_length=100)

    def create(self, validated_data):
        return location.objects.create(**validated_data) 
    
    def update(self, instance, validated_data):
        instance.locationName = validated_data.get('locationName', instance.locationName)
        instance.save()
        return instance

class FeedSerializer(serializers.Serializer):
    # class Meta:
    #     model = Feed
    #     fields = ('id', 'FeedName','FeedLocation')

    id = serializers.IntegerField(read_only=True)
    FeedName = serializers.CharField(max_length =100)
    FeedLocation = serializers.PrimaryKeyRelatedField(queryset = location.objects.all())

    def create(self, validated_data):
        Feed_instance= Feed.objects.create(**validated_data)
        return Feed_instance
    
    def update(self, instance, validated_data):
       instance.FeedName = validated_data.get('FeedName', instance.FeedName)
       instance.FeedLocation = validated_data.get('FeedLocation', instance.FeedLocation)
       instance.save()
       return instance
       
class ItemSerializer(serializers.Serializer):
    # class Meta:
    #     model = Item
    #     fields = ('id','ItemName','ItemPlace')
    id = serializers.IntegerField(read_only=True)
    ItemName = serializers.CharField(max_length=100)
    ItemPlace = serializers.PrimaryKeyRelatedField(many = True, queryset=Feed.objects.all())

    def create(self, validated_data):
        Feeds = validated_data.pop('ItemPlace')
        Item_instance = Item.objects.create(**validated_data)
        Item_instance.ItemPlace.set(Feeds)
        return Item_instance

    def update(self, instance, validated_data):
        if 'ItemPlace' in validated_data:
            Feeds = validated_data.pop('ItemPlace')
            instance.ItemPlace.set(Feeds)
        instance.save()
        return instance




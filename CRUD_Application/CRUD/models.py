from django.db import models


class location(models.Model):
    locationName = models.CharField(max_length=100)

    def __str__(self):
        return self.locationName
    
class Feed(models.Model):
    FeedName = models.CharField(max_length = 100)
    FeedLocation = models.ForeignKey(location, on_delete = models.CASCADE, related_name='FeedLocation') 

    def __str__(self): 
        return self.FeedName
    
class Item(models.Model):
    ItemName = models.CharField(max_length=150)
    ItemPlace = models.ManyToManyField(Feed, related_name='ItemPlace')

    def __str__(self):
        return self.ItemName
    


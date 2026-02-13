from .views import locationList, locationDetails, FeedList, FeedDetails, ItemList, ItemDetails
from django.urls import path

urlpatterns = [
    path('Item/', ItemList.as_view()),
    path('Item/<int:pk>/', ItemDetails.as_view()),
    path('location/', locationList.as_view()),
    path('location/<int:pk>/', locationDetails.as_view()),
    path('Feed/', FeedList.as_view()),
    path('Feed/<int:pk>/', FeedDetails.as_view()),
]

from django.urls import path

from .views import *

urlpatterns = [
    path('actors/',ActorListCreateAPIView.as_view()),
    path('actors/<int:pk>/',ActorRetrieveUpdateDestroyAPIView.as_view()),
    path('movies/',MovieListCreateAPIView.as_view()),
    path('movies/<int:pk>/',MovieRetrieveUpdateDestroyAPIView.as_view()),
    path('reviews/',ReviewListCreateAPIView.as_view()),
    path('reviews/<int:pk>/',ReviewRetrieveUpdateDestroyAPIView.as_view()),
    path('favorites/',FavoriteListCreateAPIView.as_view()),
    path('favorites/<int:pk>',FavoriteRetrieveUpdateDestroyAPIView.as_view()),
]
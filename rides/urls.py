from django.urls import path
from . import views





urlpatterns = [
    path('rides/', views.list_rides, name='list_rides'),
    path('create/', views.create_ride, name='create_ride'),
    path('<int:pk>/', views.get_ride, name='get_ride'),
    path('<int:pk>/update/', views.update_ride, name='update_ride'),
    path('<int:pk>/delete/', views.delete_ride, name='delete_ride'),
]
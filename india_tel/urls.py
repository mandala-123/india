from django.urls import path
from india_tel import views
    
urlpatterns = [
    path("Hyderabad/", views.Hyderabad, name="Hyderabad"),
    path("Warangal/", views.Warangal, name="Warangal")
]
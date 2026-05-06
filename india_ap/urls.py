from django.urls import path
from india_ap import views

urlpatterns=[
    path("chittor/",views.chittor,name="chittor"),
]
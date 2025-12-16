from django.urls import path, include
from .views import index

urlpatterns = [
    path("", index),  # Serve HTML at root
    path("api/", include("redeem.urls")),  # API

]

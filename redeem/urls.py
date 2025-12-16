from django.urls import path
from .views import redeem_code

urlpatterns = [
    path("redeem/", redeem_code),
]

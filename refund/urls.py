from django.urls import path
from .views import refund_policy

urlpatterns = [
    path('', refund_policy, name='refund_policy'),
]

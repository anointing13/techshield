from django.urls import path
from . import views

urlpatterns = [
    path('plans-pricing/', views.plans_pricing, name='plans_pricing'),
    path('submit-inquiry/', views.submit_inquiry, name='submit_inquiry'),
]

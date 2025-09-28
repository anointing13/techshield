from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('service/', views.service, name='service'),
    path("download/", views.downloads_view, name="download"),
    path('document/', views.document, name='document'),
    path('contact/', views.contact, name='contact'),
    path('project/<int:pk>/', views.project, name='project'),
    path("consultation/", views.consultation_view, name="consultation"),
]
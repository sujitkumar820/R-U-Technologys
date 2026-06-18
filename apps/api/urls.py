from django.urls import path
from . import views

app_name = 'api'

urlpatterns = [
    path('', views.home, name='home'),
    path('testimonials/', views.TestimonialAPIView.as_view(), name='testimonials'),
    path('services/', views.ServiceAPIView.as_view(), name='services'),
    path('contact/', views.ContactAPIView.as_view(), name='contact'),
    path('careers/', views.CareerAPIView.as_view(), name='careers'),
]
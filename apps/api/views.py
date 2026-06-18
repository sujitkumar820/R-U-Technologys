from django.shortcuts import render
from django.http import JsonResponse
from django.views import View

# Simple test view
def home(request):
    return JsonResponse({'message': 'API is working!'})

# Empty views to avoid errors
class TestimonialAPIView(View):
    def get(self, request):
        return JsonResponse({'message': 'Testimonials API endpoint'})

class ServiceAPIView(View):
    def get(self, request):
        return JsonResponse({'message': 'Services API endpoint'})

class ContactAPIView(View):
    def post(self, request):
        return JsonResponse({'message': 'Contact form endpoint'})

class CareerAPIView(View):
    def get(self, request):
        return JsonResponse({'message': 'Careers API endpoint'})
from django.urls import path
from django.views.generic import TemplateView
from . import views

app_name = 'contact'

urlpatterns = [
    path('', views.contact, name='contact'),  # ← Changed to function view
    path('quote-request/', TemplateView.as_view(template_name='contact/quote-request.html'), name='quote'),
    path('thank-you/', TemplateView.as_view(template_name='contact/thank-you.html'), name='thank_you'),
]
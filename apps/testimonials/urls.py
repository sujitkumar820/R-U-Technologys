from django.urls import path
from django.views.generic import TemplateView

app_name = 'testimonials'

urlpatterns = [
    path('', TemplateView.as_view(template_name='components/testimonials.html'), name='testimonials'),
]
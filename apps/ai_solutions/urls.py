from django.urls import path
from django.views.generic import TemplateView
from . import views

app_name = 'ai_solutions'

urlpatterns = [
    path('', TemplateView.as_view(template_name='services/ai-solutions.html'), name='ai_solutions'),
]
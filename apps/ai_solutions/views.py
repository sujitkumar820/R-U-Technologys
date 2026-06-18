from django.shortcuts import render
from django.views.generic import TemplateView

class AISolutionsView(TemplateView):
    template_name = 'services/ai-solutions.html'
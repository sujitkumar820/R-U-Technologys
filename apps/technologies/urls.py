from django.urls import path
from django.views.generic import TemplateView

app_name = 'technologies'

urlpatterns = [
    path('', TemplateView.as_view(template_name='components/technologies.html'), name='technologies'),
]
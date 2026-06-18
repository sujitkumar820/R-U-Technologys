from django.urls import path
from django.views.generic import TemplateView

app_name = 'services'

urlpatterns = [
    path('', TemplateView.as_view(template_name='services/services.html'), name='services'),
    path('web-development/', TemplateView.as_view(template_name='services/web-development.html'), name='web_development'),
    path('mobile-app-development/', TemplateView.as_view(template_name='services/mobile-app-development.html'), name='mobile_app'),
    path('ui-ux-design/', TemplateView.as_view(template_name='services/ui-ux-design.html'), name='ui_ux'),
    path('digital-marketing/', TemplateView.as_view(template_name='services/digital-marketing.html'), name='digital_marketing'),
    path('seo/', TemplateView.as_view(template_name='services/seo.html'), name='seo'),
    path('ecommerce-development/', TemplateView.as_view(template_name='services/ecommerce-development.html'), name='ecommerce'),
    path('ai-solutions/', TemplateView.as_view(template_name='services/ai-solutions.html'), name='ai_solutions'),
    path('service-detail/', TemplateView.as_view(template_name='services/service-detail.html'), name='service_detail'),
    path('cloud-devops/', TemplateView.as_view(template_name='services/cloud-devops.html'), name='cloud_devops'),
]
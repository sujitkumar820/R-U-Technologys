from django.urls import path
from django.views.generic import TemplateView

app_name = 'careers'

urlpatterns = [
    path('', TemplateView.as_view(template_name='careers/careers.html'), name='careers'),
    path('job-detail/', TemplateView.as_view(template_name='careers/job-detail.html'), name='job_detail'),
    path('apply/', TemplateView.as_view(template_name='careers/apply-job.html'), name='apply_job'),
    path('application-success/', TemplateView.as_view(template_name='careers/application-success.html'), name='success'),
]
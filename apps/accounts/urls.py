from django.urls import path
from django.views.generic import TemplateView
from . import views

app_name = 'accounts'

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),
    
    # Dashboard pages (all your dashboard templates)
    path('dashboard/', TemplateView.as_view(template_name='dashboard/dashboard.html'), name='dashboard'),
    path('dashboard/profile/', TemplateView.as_view(template_name='dashboard/profile.html'), name='dashboard_profile'),
    path('dashboard/projects/', TemplateView.as_view(template_name='dashboard/projects.html'), name='dashboard_projects'),
    path('dashboard/blog-management/', TemplateView.as_view(template_name='dashboard/blog-management.html'), name='blog_management'),
    path('dashboard/services-management/', TemplateView.as_view(template_name='dashboard/services-management.html'), name='services_management'),
    path('dashboard/inquiries/', TemplateView.as_view(template_name='dashboard/inquiries.html'), name='inquiries'),
    path('dashboard/settings/', TemplateView.as_view(template_name='dashboard/settings.html'), name='dashboard_settings'),
]
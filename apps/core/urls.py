from django.urls import path
from django.views.generic import TemplateView
from . import views

app_name = 'core'

urlpatterns = [
    # Home page
    path('', TemplateView.as_view(template_name='index.html'), name='home'),
    
    # Core pages
    path('about/', TemplateView.as_view(template_name='core/about.html'), name='about'),
    path('faq/', TemplateView.as_view(template_name='core/faq.html'), name='faq'),
    path('pricing/', TemplateView.as_view(template_name='core/pricing.html'), name='pricing'),
    path('team/', TemplateView.as_view(template_name='core/team.html'), name='team'),
    path('privacy-policy/', TemplateView.as_view(template_name='core/privacy-policy.html'), name='privacy'),
    path('terms/', TemplateView.as_view(template_name='core/terms-and-conditions.html'), name='terms'),
    
    # Blog (using your existing templates)
    path('blog/', TemplateView.as_view(template_name='blog/blog-list.html'), name='blog'),
    path('blog/category/', TemplateView.as_view(template_name='blog/blog-category.html'), name='blog_category'),
    path('blog/detail/', TemplateView.as_view(template_name='blog/blog-detail.html'), name='blog_detail'),
    path('blog/tag/', TemplateView.as_view(template_name='blog/blog-tag.html'), name='blog_tag'),
    
    # Portfolio (using your existing templates)
    path('portfolio/', TemplateView.as_view(template_name='portfolio/portfolio-grid.html'), name='portfolio'),
    path('portfolio/list/', TemplateView.as_view(template_name='portfolio/portfolio-list.html'), name='portfolio_list'),
    path('portfolio/detail/', TemplateView.as_view(template_name='portfolio/portfolio-detail.html'), name='portfolio_detail'),
    path('portfolio/case-study/', TemplateView.as_view(template_name='portfolio/case-study.html'), name='case_study'),
]
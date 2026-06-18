# project/urls.py

from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.core.urls')),
    path('accounts/', include('apps.accounts.urls')),
    path('ai-solutions/', include('apps.ai_solutions.urls')),
    path('api/', include('apps.api.urls')),
    path('careers/', include('apps.careers.urls')),
    path('contact/', include('apps.contact.urls')),
    path('services/', include('apps.services.urls')),
    path('technologies/', include('apps.technologies.urls')),
    path('testimonials/', include('apps.testimonials.urls'))
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
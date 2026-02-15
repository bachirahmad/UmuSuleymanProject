from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('website.urls')),  
    path('accounts/', include('accounts.urls', namespace='accounts')),
    path('cms/', include('cms.urls', namespace='cms')),
    path('school/', include('school.urls', namespace='school')),
    path('orphanage/', include('orphanage.urls')),
]

# Servir les fichiers media et static en développement
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
from django.contrib import admin
from django.urls import path , include
from . import *
from django.conf import settings
from django.conf.urls.static import static

handler404 = 'base.views.my_404_page'
urlpatterns = [
    path('ckeditor/', include('ckeditor_uploader.urls')),
    path('admin/', admin.site.urls),
    path('',include('base.urls'))
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)


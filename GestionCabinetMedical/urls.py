from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from AppointmentApp import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="index"),
    path("", include("AccountApp.urls")),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
from django.contrib import admin
from django.urls import path, include


urlpatterns = [
    path('admin/', admin.site.urls),
    # Lab 1 - cerinta 2: rutele aplicatiei sunt montate sub prefixul aplicatie_vestimentara/
    path("aplicatie_vestimentara/", include("aplicatie_vestimentara.urls")),
]
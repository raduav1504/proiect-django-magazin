from django.urls import path, re_path
from . import views


urlpatterns = [
    path("", views.index, name="index"),
    path("info", views.info, name="info"),
    path("log", views.log, name="log"),
    path("istoric", views.istoric, name="istoric"),
    path("despre", views.despre, name="despre"),
    path("produse", views.in_lucru, name="produse"),
    path("contact", views.in_lucru, name="contact"),
    path("cos_virtual", views.in_lucru, name="cos_virtual"),
    path("livrare", views.in_lucru, name="livrare"),
    path("intrebari", views.in_lucru, name="intrebari"),
    re_path(r'^accesare(?P<id>\d+)$', views.accesare, name="accesare"),
    path("interzis", views.interzis, name="interzis"),
]
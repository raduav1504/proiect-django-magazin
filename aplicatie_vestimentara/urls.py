from django.urls import path, re_path
from . import views
from django.contrib.sitemaps import GenericSitemap
from django.contrib.sitemaps.views import sitemap
from .models import Categorie
from .sitemaps import ProdusSitemap, VederiStaticeSitemap

info_categorii = {
    'queryset': Categorie.objects.all(),
}

sitemaps = {
    'produse': ProdusSitemap,
    'categorii': GenericSitemap(info_categorii, priority=0.6, changefreq='monthly'),
    'static': VederiStaticeSitemap,
}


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
    path("adauga_produs", views.adauga_produs, name="adauga_produs"),
    path("produs/<int:id>", views.produs, name="produs"),
    path("categorie/<int:id>", views.categorie, name="categorie"),
    path("sitemap.xml", sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    path("inregistrare", views.inregistrare, name="inregistrare"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("profil", views.profil, name="profil"),
    path("schimba_parola", views.schimba_parola, name="schimba_parola"),
    path("editeaza_date", views.editeaza_date, name="editeaza_date"),
]
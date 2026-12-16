from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import Produs


class ProdusSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        return Produs.objects.all()

    def lastmod(self, obj):
        return obj.data_adaugare


class VederiStaticeSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.5

    def items(self):
        return ['index', 'despre', 'istoric', 'produse', 'contact', 'livrare', 'intrebari']

    def location(self, item):
        return reverse(item)
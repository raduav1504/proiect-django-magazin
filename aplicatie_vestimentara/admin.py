from django.contrib import admin
from django.utils.html import format_html
from .models import Categorie, Brand, Material, Depozit, Sectiune, Produs, Furnizor, Campanie, CustomUser, Profil

class CategorieAdmin(admin.ModelAdmin):
    fields = ('nume', 'anotimp', 'culoare', 'sigla', 'descriere')
    search_fields = ('nume', 'descriere')
    search_help_text = "Caută după numele sau descrierea categoriei."


class BrandAdmin(admin.ModelAdmin):
    search_fields = ('nume', 'tara_origine')
    search_help_text = "Caută după numele brandului sau țara de origine."


class MaterialAdmin(admin.ModelAdmin):
    search_fields = ('nume', 'instructiuni_spalare')
    search_help_text = "Caută după numele materialului sau instrucțiunile de spălare."


class DepozitAdmin(admin.ModelAdmin):
    search_fields = ('oras', 'adresa')
    search_help_text = "Caută după orașul sau adresa depozitului."


class SectiuneAdmin(admin.ModelAdmin):
    search_fields = ('tip_produse', 'depozit__oras')
    search_help_text = "Caută după tipul de produse sau orașul depozitului."


class ProdusAdmin(admin.ModelAdmin):
    actions = ['pune_la_reducere', 'scoate_de_la_reducere']

    @admin.action(description="Pune produsele selectate la reducere")
    def pune_la_reducere(self, request, queryset):
        queryset.update(in_reducere=True)

    @admin.action(description="Scoate produsele selectate de la reducere")
    def scoate_de_la_reducere(self, request, queryset):
        queryset.update(in_reducere=False)
    @admin.display(description="Preț", ordering='pret')
    def pret_formatat(self, obj):
        return format_html('<b style="color: green;">{} lei</b>', obj.pret)

    list_display = ('nume', 'pret_formatat', 'stoc', 'brand__nume', 'brand__tara_origine')
    search_fields = ('nume', 'descriere')
    search_help_text = "Caută după numele sau descrierea produsului."
    ordering = ('-pret',)
    list_filter = ('categorie', 'gen', 'in_reducere', 'brand')
    list_per_page = 5
    fieldsets = (
        ('Date generale', {
            'fields': ('nume', 'descriere', 'pret', 'stoc', 'gen', 'in_reducere', 'categorie', 'brand', 'materiale', 'sectiuni')
        }),
        ('Date suplimentare', {
            'fields': ('marimi', 'imagine', 'furnizor'),
            'classes': ('collapse',),
        }),
    )


class FurnizorAdmin(admin.ModelAdmin):
    search_fields = ('nume', 'email')
    search_help_text = "Caută după numele sau adresa de e-mail a furnizorului."


class CampanieAdmin(admin.ModelAdmin):
    search_fields = ('nume', 'produse__nume')
    search_help_text = "Caută după numele campaniei sau numele unui produs promovat."


admin.site.register(Categorie, CategorieAdmin)
admin.site.register(Brand, BrandAdmin)
admin.site.register(Material, MaterialAdmin)
admin.site.register(Depozit, DepozitAdmin)
admin.site.register(Sectiune, SectiuneAdmin)
admin.site.register(Produs, ProdusAdmin)
admin.site.register(Furnizor, FurnizorAdmin)
admin.site.register(Campanie, CampanieAdmin)
admin.site.register(CustomUser)
admin.site.register(Profil)

admin.site.site_title = "Admin Magazin Vestimentar"
admin.site.site_header = "Administrare Magazin Vestimentar"
admin.site.index_title = "Bine ai venit în panoul de administrare al magazinului"
admin.site.site_url = "/aplicatie_vestimentara/"
from django.db import models
from django.contrib.postgres.fields import ArrayField
from django.urls import reverse
from django.conf import settings
from django.contrib.auth.models import AbstractUser


class Categorie(models.Model):
    class Meta:
        verbose_name_plural = "Categorii"
        ordering = ['nume']
        constraints = [
            models.CheckConstraint(condition=models.Q(culoare__startswith='#'), name='culoare_hex', violation_error_message="Culoarea trebuie să înceapă cu #."),
        ]
    class Anotimp(models.TextChoices):
        VARA = 'vara', 'Vară'
        IARNA = 'iarna', 'Iarnă'
        TOT_ANUL = 'tot_anul', 'Tot anul'

    nume = models.CharField(max_length=50, unique=True, error_messages={'unique': "Categoria există deja."})
    descriere = models.TextField()
    culoare = models.CharField(max_length=20, help_text="Culoare în format hexazecimal, de exemplu #ff0000. Se folosește la stilizarea categoriei pe site.")
    sigla = models.CharField(max_length=100, help_text="Calea către imaginea siglei sau numele unui icon FontAwesome, de exemplu fa-shirt.")
    anotimp = models.CharField(max_length=20, choices=Anotimp.choices)

    def __str__(self):
        return f"{self.nume}"
    def get_absolute_url(self):
        return reverse('categorie', kwargs={'id': self.id})


class Brand(models.Model):
    class Meta:
        verbose_name_plural = "Branduri"
    nume = models.CharField(max_length=50)
    tara_origine = models.CharField(max_length=50, null=True)
    an_infiintare = models.PositiveIntegerField(null=True)
    site_web = models.URLField(null=True, error_messages={'invalid': "Link invalid."})

    def __str__(self):
        return f"{self.nume} ({self.tara_origine})"


class Material(models.Model):
    class Meta:
        verbose_name_plural = "Materiale"
    nume = models.CharField(max_length=50)
    natural = models.BooleanField()
    instructiuni_spalare = models.TextField(null=True)

    def __str__(self):
        return f"{self.nume}"


class Depozit(models.Model):
    class Meta:
        verbose_name_plural = "Depozite"
        constraints = [
            models.CheckConstraint(condition=models.Q(capacitate__gt=0), name='capacitate_pozitiva', violation_error_message="Capacitatea trebuie să fie mai mare ca 0."),
        ]
    oras = models.CharField(max_length=50)
    adresa = models.CharField(max_length=200)
    capacitate = models.PositiveIntegerField(help_text="Numărul maxim de produse care pot fi păstrate în depozit.")

    def __str__(self):
        return f"Depozit {self.oras}"


class Sectiune(models.Model):
    class Meta:
        verbose_name_plural = "Sectiuni"
        constraints = [
            models.CheckConstraint(condition=models.Q(numar__gte=1) & models.Q(numar__lte=100), name='numar_sectiune', violation_error_message="Numărul secțiunii trebuie să fie între 1 și 100."),
        ]
    depozit = models.ForeignKey(Depozit, on_delete=models.CASCADE)
    numar = models.PositiveIntegerField(help_text="Numărul secțiunii în cadrul depozitului. Același număr poate exista în depozite diferite.")
    tip_produse = models.CharField(max_length=50, null=True)
    climatizata = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.depozit} - sectiunea {self.numar}"
    
class Furnizor(models.Model):
    class Meta:
        verbose_name_plural = "Furnizori"

    nume = models.CharField(max_length=50)
    email = models.EmailField()
    telefon = models.CharField(max_length=15)

    def __str__(self):
        return f"{self.nume}"


class Produs(models.Model):
    class Meta:
        verbose_name_plural = "Produse"
        ordering = ['-data_adaugare']
        constraints = [
            models.CheckConstraint(condition=models.Q(pret__gt=0), name='pret_pozitiv', violation_error_message="Prețul trebuie să fie mai mare ca 0."),
            models.CheckConstraint(condition=models.Q(stoc__lte=10000), name='stoc_maxim', violation_error_message="Stocul nu poate depăși 10000."),
        ]
        indexes = [
            models.Index(fields=['nume'], name='produs_nume_idx'),
            models.Index(fields=['pret'], name='produs_pret_idx'),
            models.Index(fields=['gen'], name='produs_gen_idx'),
            models.Index(fields=['-data_adaugare'], name='produs_data_idx'),
        ]
    class Gen(models.TextChoices):
        BARBATI = 'barbati', 'Bărbați'
        FEMEI = 'femei', 'Femei'
        UNISEX = 'unisex', 'Unisex'

    nume = models.CharField(max_length=100, error_messages={'max_length': "Nume prea lung."})
    descriere = models.TextField(null=True)
    pret = models.DecimalField(max_digits=8, decimal_places=2, help_text="Prețul în lei, cu TVA inclus.", error_messages={'invalid': "Preț invalid."})
    stoc = models.PositiveIntegerField(default=0)
    gen = models.CharField(max_length=20, choices=Gen.choices, default=Gen.UNISEX, error_messages={'invalid_choice': "Gen invalid."})
    data_adaugare = models.DateTimeField(auto_now_add=True)
    in_reducere = models.BooleanField(default=False)
    marimi = ArrayField(models.CharField(max_length=5), default=list, blank=True, help_text="Mărimile disponibile, separate prin virgulă, de exemplu S,M,L,XL.")
    categorie = models.ForeignKey(Categorie, on_delete=models.CASCADE)
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    furnizor = models.ForeignKey(Furnizor, on_delete=models.SET_NULL, null=True, blank=True)
    materiale = models.ManyToManyField(Material)
    sectiuni = models.ManyToManyField(Sectiune)
    imagine = models.ImageField(upload_to='produse/', null=True, blank=True)
    
    def __str__(self):
        return f"{self.nume}"
    def get_absolute_url(self):
        return reverse('produs', kwargs={'id': self.id})

class Campanie(models.Model):
    class Meta:
        verbose_name_plural = "Campanii"

    nume = models.CharField(max_length=100)
    data_inceput = models.DateField()
    data_sfarsit = models.DateField()
    buget = models.DecimalField(max_digits=10, decimal_places=2)
    produse = models.ManyToManyField(Produs, blank=True)

    def __str__(self):
        return f"{self.nume}"
    
    
class CustomUser(AbstractUser):
    telefon = models.CharField(max_length=15)
    tara = models.CharField(max_length=50)
    oras = models.CharField(max_length=50)


class Profil(models.Model):
    class Meta:
        verbose_name_plural = "Profiluri"

    class Marime(models.TextChoices):
        XS = "XS", "XS"
        S = "S", "S"
        M = "M", "M"
        L = "L", "L"
        XL = "XL", "XL"

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    data_nasterii = models.DateField(null=True, blank=True)
    adresa = models.CharField(max_length=200, null=True, blank=True)
    marime_preferata = models.CharField(max_length=2, choices=Marime.choices, null=True, blank=True)

    def __str__(self):
        return f"Profil {self.user.username}"


class Departament(models.Model):
    class Meta:
        verbose_name_plural = "Departamente"

    nume = models.CharField(max_length=100)
    descriere = models.TextField(null=True, blank=True)
    sef = models.OneToOneField('Angajat', on_delete=models.SET_NULL, null=True, blank=True, related_name="departament_condus")

    def __str__(self):
        return self.nume


class Angajat(models.Model):
    class Meta:
        verbose_name_plural = "Angajati"

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    departament = models.ForeignKey(Departament, on_delete=models.CASCADE)
    functie = models.CharField(max_length=100)
    salariu = models.DecimalField(max_digits=8, decimal_places=2)
    data_angajare = models.DateField()

    def __str__(self):
        return f"{self.user.username} - {self.functie}"


class Comanda(models.Model):
    class Meta:
        verbose_name_plural = "Comenzi"

    class Status(models.TextChoices):
        NOUA = "noua", "Noua"
        TRIMISA = "trimisa", "Trimisa"
        LIVRATA = "livrata", "Livrata"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    data_comanda = models.DateField(auto_now_add=True)
    prin_curier = models.BooleanField(default=True)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.NOUA)
    produse = models.ManyToManyField(Produs, through='ProdusComanda')

    def __str__(self):
        return f"Comanda {self.id}"


class ProdusComanda(models.Model):
    comanda = models.ForeignKey(Comanda, on_delete=models.CASCADE)
    produs = models.ForeignKey(Produs, on_delete=models.CASCADE)
    cantitate = models.PositiveIntegerField(default=1)


class Review(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    produs = models.ForeignKey(Produs, on_delete=models.CASCADE)
    nota = models.IntegerField()
    comentariu = models.TextField()
    data = models.DateField(auto_now_add=True)


class Voucher(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    cod = models.CharField(max_length=20, unique=True)
    procent = models.IntegerField()
    data_expirare = models.DateField()

    def __str__(self):
        return self.cod


class Notificare(models.Model):
    class Meta:
        verbose_name_plural = "Notificari"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    mesaj = models.TextField()
    data = models.DateField(auto_now_add=True)
    citita = models.BooleanField(default=False)
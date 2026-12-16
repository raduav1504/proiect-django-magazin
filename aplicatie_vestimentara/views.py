from django.shortcuts import render, redirect
from datetime import datetime
from django.contrib import messages
from django.conf import settings
import logging
from .models import Produs, Categorie, Profil
from .forms import ProdusForm, CustomUserCreationForm, CustomAuthenticationForm, EditareUserForm
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import login, logout, update_session_auth_hash

logger = logging.getLogger("aplicatie_vestimentara")

ZILE = ["Luni", "Marți", "Miercuri", "Joi", "Vineri", "Sâmbătă", "Duminică"]
LUNI = ["Ianuarie", "Februarie", "Martie", "Aprilie", "Mai", "Iunie",
        "Iulie", "August", "Septembrie", "Octombrie", "Noiembrie", "Decembrie"]

accesari=[]
class Accesare:
    contor=1
    def __init__(self, ip_client, parametri={}, url=""):
        self.id= Accesare.contor
        Accesare.contor+=1
        self.ip_client=ip_client
        self.parametri=parametri
        self.url=url
        self.data=datetime.now()

    def lista_parametri(self):
        lista=[]
        for nume, valoare in self.parametri.items():
            if valoare == "":
                valoare = None
            lista.append((nume,valoare))
        return lista

    def string_url(self):
        return self.url

    def pagina(self):
        fara_parametri= self.url.split("?")[0]
        return fara_parametri.split("/aplicatie_vestimentara")[1]

    def calculeaza_data(self, format="%A, %-d %B %Y, %H:%M:%S", tip=""):
        if tip == "zi":
            format = "%-d %B %Y"
        elif tip == "timp":
            format = "%H:%M:%S"
        format = format.replace("%A", "{zi}").replace("%B", "{luna}")
        format = format.replace("%-d", str(self.data.day))
        rezultat = self.data.strftime(format)
        rezultat = rezultat.replace("{zi}", ZILE[self.data.weekday()])
        rezultat = rezultat.replace("{luna}", LUNI[self.data.month - 1])
        return rezultat

    def __str__(self):
        return (f"id: {self.id}\n"
                f"ip_client: {self.ip_client}\n"
                f"string_url: {self.string_url()}\n"
                f"pagina: {self.pagina()}\n"
                f"calculeaza_data: {self.calculeaza_data()}\n"
                f"lista_parametri: {self.lista_parametri()}\n")


def index(request):
    a=Accesare(request.ip_client, request.GET, request.build_absolute_uri())
    accesari.append(a)
    print(a)
    messages.info(request, "Bine ai venit in magazinul nostru!")
    logger.debug(f"Pagina principala accesata, accesarea {a.id}")
    return render(request, "index.html")

def info(request):
    a=Accesare(request.ip_client, request.GET, request.build_absolute_uri())
    accesari.append(a)
    print(a)
    messages.debug(request, f"Accesarea {a.id} a fost inregistrata.")
    tip = request.GET.get("data", "")
    logger.debug(f"Pagina info ceruta cu data={tip}")
    if tip not in ("", "zi", "timp"):
        messages.warning(request, "Parametrul data poate fi doar zi sau timp.")
        logger.warning(f"Valoare invalida pentru data: {tip}")
    return render(request, "info.html", {"data": a.calculeaza_data(tip=tip)})

def log(request):
    a=Accesare(request.ip_client, request.GET, request.build_absolute_uri())
    accesari.append(a)
    print(a)
    messages.debug(request, f"Numar total de accesari: {len(accesari)}")
    logger.info("Pagina log a fost accesata")

    ultimele=request.GET.get("ultimele")
    iduri=request.GET.getlist("iduri")
    dubluri=request.GET.get("dubluri", "false")=="true"
    eroare=""
    if iduri:
        de_afisat=[]
        vazute=[]
        for grup in iduri:
            for bucata in grup.split(","):
                bucata=bucata.strip()
                if not bucata.isdigit():
                    continue
                id_cerut=int(bucata)
                if id_cerut in vazute and not dubluri:
                    continue
                vazute.append(id_cerut)
                gasit=False
                for acc in accesari:
                    if acc.id==id_cerut:
                        de_afisat.append(acc)
                        gasit=True
                if not gasit:
                    eroare+=f"Nu exista accesarea cu id-ul {id_cerut}. "
    elif ultimele is None:
        de_afisat=accesari
    elif not ultimele.isdigit():
        de_afisat=[]
        eroare="parametrul trebuie sa fie un numar intreg pozitiv"
        messages.error(request, "Parametrul ultimele trebuie sa fie un numar intreg pozitiv.")
        logger.error(f"Parametrul ultimele invalid: {ultimele}")
    else:
        n=int(ultimele)
        if n==0:
            de_afisat=[]
        else:
            de_afisat=accesari[-n:]
        if n>len(accesari):
            eroare=f"Exista doar {len(accesari)} accesari fata de {n} accesari cerute"
            messages.warning(request, f"Ai cerut {n} accesari, dar exista doar {len(accesari)}.")
            logger.warning(f"Cerute {n} accesari, exista {len(accesari)}")
        else:
            messages.success(request, f"Se afiseaza ultimele {n} accesari.")

    tabel=request.GET.get("tabel")
    coloane_posibile=["id", "ip_client", "url", "parametri", "data"]
    coloane=[]
    randuri=[]
    if tabel:
        if tabel=="tot":
            coloane=coloane_posibile
        else:
            for col in tabel.split(","):
                col=col.strip()
                if col in coloane_posibile:
                    coloane.append(col)
                else:
                    eroare+=f"Coloana {col} nu exista. "
        for acc in de_afisat:
            valori={
                "id": acc.id,
                "ip_client": acc.ip_client,
                "url": acc.url,
                "parametri": acc.lista_parametri(),
                "data": acc.calculeaza_data(),
            }
            rand=[]
            for col in coloane:
                rand.append(valori[col])
            randuri.append(rand)

    numar_pe_pagina={}
    for acc in accesari:
        pag=acc.pagina()
        if pag in numar_pe_pagina:
            numar_pe_pagina[pag]+=1
        else:
            numar_pe_pagina[pag]=1
    cea_mai_accesata=max(numar_pe_pagina, key=numar_pe_pagina.get)
    cea_mai_putin_accesata=min(numar_pe_pagina, key=numar_pe_pagina.get)

    numar_accesari=None
    if request.GET.get("accesari")=="nr":
        numar_accesari=len(accesari)

    detalii=[]
    if request.GET.get("accesari")=="detalii":
        for acc in accesari:
            detalii.append(acc.calculeaza_data())

    return render(request, "log.html", {
        "de_afisat": de_afisat,
        "coloane": coloane,
        "randuri": randuri,
        "eroare": eroare,
        "cea_mai_accesata": cea_mai_accesata,
        "cea_mai_putin_accesata": cea_mai_putin_accesata,
        "numar_accesari": numar_accesari,
        "detalii": detalii,
        "parametri": a.lista_parametri(),
    })

def istoric(request):
    a=Accesare(request.ip_client, request.GET, request.build_absolute_uri())
    accesari.append(a)
    print(a)
    return render(request, "istoric.html")


def despre(request):
    a=Accesare(request.ip_client, request.GET, request.build_absolute_uri())
    accesari.append(a)
    print(a)
    return render(request, "despre.html")

def in_lucru(request):
    a=Accesare(request.ip_client, request.GET, request.build_absolute_uri())
    accesari.append(a)
    print(a)
    messages.info(request, "Pagina este inca in lucru.")
    logger.info(f"Pagina in lucru accesata: {a.pagina()}")
    return render(request, "in_lucru.html")

def accesare(request, id):
    a=Accesare(request.ip_client, request.GET, request.build_absolute_uri())
    accesari.append(a)
    print(a)
    gasita=None
    for acc in accesari:
        if acc.id==int(id):
            gasita=acc
    if gasita:
        messages.success(request, f"Accesarea {id} a fost gasita.")
    else:
        messages.error(request, f"Nu exista accesarea cu id-ul {id}.")
        logger.error(f"Accesarea {id} nu exista")
    return render(request, "accesare.html", {"acc": gasita, "id": id})

def interzis(request):
    request.session["nr_403"] = request.session.get("nr_403", 0) + 1
    logger.critical(f"Acces interzis, incercarea {request.session['nr_403']}")
    if request.session["nr_403"] > settings.N_MAX_403:
        logger.critical("Numarul maxim de accesari interzise a fost depasit")
    return render(request, "403.html", {
        "titlu": "",
        "mesaj_personalizat": "Pagina /interzis este folosită doar pentru testarea erorii 403.",
        "nr_403": request.session["nr_403"],
        "n_max": settings.N_MAX_403,
    }, status=403)
    
def adauga_produs(request):
    if request.method == 'POST':
        form = ProdusForm(request.POST)
        if form.is_valid():
            produs = form.save(commit=False)
            pret_achizitie = form.cleaned_data['pret_achizitie']
            procent_adaos = form.cleaned_data['procent_adaos']
            produs.pret = round(pret_achizitie * (100 + procent_adaos) / 100, 2)
            produs.save()
            messages.success(request, f"Produsul {produs.nume} a fost adaugat cu pretul {produs.pret} lei.")
            return redirect('adauga_produs')
    else:
        form = ProdusForm()
    return render(request, 'adauga_produs.html', {'form': form})

def produs(request, id):
    p = Produs.objects.get(id=id)
    return render(request, "produs.html", {"produs": p})

def categorie(request, id):
    c = Categorie.objects.get(id=id)
    return render(request, "categorie.html", {"categorie": c})

def inregistrare(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            data_nasterii = form.cleaned_data['data_nasterii']
            adresa = form.cleaned_data['adresa']
            marime_preferata = form.cleaned_data['marime_preferata']
            if data_nasterii or adresa or marime_preferata:
                Profil.objects.create(user=user, data_nasterii=data_nasterii, adresa=adresa, marime_preferata=marime_preferata)
            messages.success(request, "Contul a fost creat.")
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, "inregistrare.html", {"form": form})



def login_view(request):
    if request.method == 'POST':
        form = CustomAuthenticationForm(data=request.POST, request=request)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if not form.cleaned_data.get('ramane_logat'):
                request.session.set_expiry(0)
            else:
                request.session.set_expiry(24*60*60)
            date_user = {
                "username": user.username,
                "prenume": user.first_name,
                "nume": user.last_name,
                "email": user.email,
                "telefon": user.telefon,
                "tara": user.tara,
                "oras": user.oras,
                "are_profil": False,
            }
            if hasattr(user, 'profil'):
                date_user["are_profil"] = True
                date_user["data_nasterii"] = str(user.profil.data_nasterii)
                date_user["adresa"] = user.profil.adresa
                date_user["marime_preferata"] = user.profil.marime_preferata
            request.session['date_user'] = date_user
            return redirect('profil')
    else:
        form = CustomAuthenticationForm()
    return render(request, "login.html", {"form": form})


def logout_view(request):
    logout(request)
    return redirect('index')

def profil(request):
    date_user = request.session.get('date_user')
    if not date_user:
        return redirect('login')
    return render(request, "profil.html", {"date_user": date_user})

def schimba_parola(request):
    if request.method == 'POST':
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            form.save()
            update_session_auth_hash(request, request.user)
            messages.success(request, 'Parola a fost actualizata')
            return redirect('profil')
        else:
            messages.error(request, 'Exista erori.')
    else:
        form = PasswordChangeForm(user=request.user)
    return render(request, "schimba_parola.html", {"form": form})

def editeaza_date(request):
    if request.method == 'POST':
        form = EditareUserForm(request.POST)
        if form.is_valid():
            user = request.user
            user.first_name = form.cleaned_data['prenume'] or user.first_name
            user.last_name = form.cleaned_data['nume'] or user.last_name
            user.email = form.cleaned_data['email'] or user.email
            user.telefon = form.cleaned_data['telefon'] or user.telefon
            user.tara = form.cleaned_data['tara'] or user.tara
            user.oras = form.cleaned_data['oras'] or user.oras
            user.save()
            if hasattr(user, 'profil'):
                profil = user.profil
            else:
                profil = Profil(user=user)
            profil.data_nasterii = form.cleaned_data['data_nasterii'] or profil.data_nasterii
            profil.adresa = form.cleaned_data['adresa'] or profil.adresa
            profil.marime_preferata = form.cleaned_data['marime_preferata'] or profil.marime_preferata
            if profil.data_nasterii or profil.adresa or profil.marime_preferata:
                profil.save()
            date_user = {
                "username": user.username,
                "prenume": user.first_name,
                "nume": user.last_name,
                "email": user.email,
                "telefon": user.telefon,
                "tara": user.tara,
                "oras": user.oras,
                "are_profil": False,
            }
            if hasattr(user, 'profil'):
                date_user["are_profil"] = True
                date_user["data_nasterii"] = str(user.profil.data_nasterii)
                date_user["adresa"] = user.profil.adresa
                date_user["marime_preferata"] = user.profil.marime_preferata
            request.session['date_user'] = date_user
            messages.success(request, "Datele au fost actualizate.")
            return redirect('profil')
    else:
        form = EditareUserForm()
    return render(request, "editeaza_date.html", {"form": form})
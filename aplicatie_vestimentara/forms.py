from django import forms
from django.core.exceptions import ValidationError
from .models import Produs
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, Profil
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

def validare_fara_caractere_speciale(value):
    for c in value:
        if not (c.isalnum() or c == " "):
            raise ValidationError("Textul poate contine doar litere, cifre si spatii.")


def validare_litera_mare(value):
    if not value[0].isupper():
        raise ValidationError("Textul trebuie sa inceapa cu litera mare.")


class ProdusForm(forms.ModelForm):
    nume = forms.CharField(
        max_length=100,
        label="Numele produsului",
        validators=[validare_fara_caractere_speciale, validare_litera_mare],
        error_messages={'required': "Numele este obligatoriu.", 'max_length': "Numele are maxim 100 de caractere."}
    )
    descriere = forms.CharField(
        widget=forms.Textarea,
        validators=[validare_litera_mare],
        error_messages={'required': "Descrierea este obligatorie."}
    )
    pret_achizitie = forms.DecimalField(
        label="Preț de achiziție (lei)",
        help_text="Prețul cu care magazinul cumpără produsul de la furnizor.",
        error_messages={'required': "Prețul de achiziție este obligatoriu.", 'invalid': "Introduceți un număr valid."}
    )
    procent_adaos = forms.IntegerField(
        label="Adaos (%)",
        help_text="Procentul adăugat peste prețul de achiziție, între 0 și 200.",
        error_messages={'required': "Adaosul este obligatoriu.", 'invalid': "Introduceți un număr întreg."}
    )

    class Meta:
        model = Produs
        fields = ['nume', 'descriere', 'stoc', 'gen', 'categorie', 'brand']
        labels = {
            'stoc': "Cantitate în stoc",
            'categorie': "Categoria produsului",
        }
        error_messages = {
            'stoc': {'required': "Stocul este obligatoriu.", 'invalid': "Stocul trebuie să fie un număr întreg."},
            'gen': {'required': "Alegeți genul.", 'invalid_choice': "Gen invalid."},
            'categorie': {'required': "Alegeți categoria.", 'invalid_choice': "Categorie invalidă."},
            'brand': {'required': "Alegeți brandul.", 'invalid_choice': "Brand invalid."},
        }

    def clean_stoc(self):
        stoc = self.cleaned_data.get('stoc')
        if stoc > 500:
            raise forms.ValidationError("Un produs nou nu poate avea mai mult de 500 de bucăți în stoc.")
        return stoc

    def clean_pret_achizitie(self):
        pret_achizitie = self.cleaned_data.get('pret_achizitie')
        if pret_achizitie <= 0:
            raise forms.ValidationError("Prețul de achiziție trebuie să fie pozitiv.")
        return pret_achizitie

    def clean_procent_adaos(self):
        procent_adaos = self.cleaned_data.get('procent_adaos')
        if procent_adaos < 0 or procent_adaos > 200:
            raise forms.ValidationError("Adaosul trebuie să fie între 0 și 200%.")
        return procent_adaos

    def clean(self):
        cleaned_data = super().clean()
        pret_achizitie = cleaned_data.get('pret_achizitie')
        procent_adaos = cleaned_data.get('procent_adaos')
        if pret_achizitie and procent_adaos is not None:
            if pret_achizitie * (100 + procent_adaos) / 100 > 5000:
                raise forms.ValidationError("Prețul final nu poate depăși 5000 de lei.")
        return cleaned_data
    
class CustomUserCreationForm(UserCreationForm):
    data_nasterii = forms.DateField(required=False, label="Data nasterii", help_text="Format: AAAA-LL-ZZ")
    adresa = forms.CharField(required=False, max_length=200)
    marime_preferata = forms.ChoiceField(required=False, label="Marime preferata", choices=[("", "---")] + Profil.Marime.choices)

    class Meta:
        model = CustomUser
        fields = ("username", "first_name", "last_name", "email", "telefon", "tara", "oras", "password1", "password2")

    def clean_telefon(self):
        telefon = self.cleaned_data.get('telefon')
        if not telefon.isdigit() or len(telefon) != 10:
            raise forms.ValidationError("Telefonul trebuie sa aiba exact 10 cifre.")
        return telefon

    def clean_tara(self):
        tara = self.cleaned_data.get('tara')
        if not tara.replace(" ", "").isalpha():
            raise forms.ValidationError("Tara trebuie sa contina doar litere.")
        return tara

    def clean_oras(self):
        oras = self.cleaned_data.get('oras')
        if not oras[0].isupper():
            raise forms.ValidationError("Orasul trebuie sa inceapa cu litera mare.")
        return oras
    
class CustomAuthenticationForm(AuthenticationForm):
    ramane_logat = forms.BooleanField(
        required=False,
        initial=False,
        label='Ramaneti logat o zi'
    )
    
class EditareUserForm(forms.Form):
    prenume = forms.CharField(required=False)
    nume = forms.CharField(required=False)
    email = forms.EmailField(required=False)
    telefon = forms.CharField(required=False)
    tara = forms.CharField(required=False)
    oras = forms.CharField(required=False)
    data_nasterii = forms.DateField(required=False, label="Data nasterii", help_text="Format: AAAA-LL-ZZ")
    adresa = forms.CharField(required=False, max_length=200)
    marime_preferata = forms.ChoiceField(required=False, label="Marime preferata", choices=[("", "---")] + Profil.Marime.choices)
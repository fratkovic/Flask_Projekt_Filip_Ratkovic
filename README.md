# Aplikacija za Fitness Studio (Rezervacija Termina)

## Opis aplikacije
Ova web aplikacija omogućuje korisnicima pregled rasporeda treninga ili dostupnih usluga studija, specijalnih promotivnih paketa, te mogućnost rezervacije termina za grupne ili individualne treninge. Administratori/Menadžeri imaju mogućnost dodavanja i uređivanja usluga/treninga u rasporedu i promotivnim ponudama, čime se pojednostavljuje upravljanje ponudom i kapacitetom studija.

## Kome je namijenjena
Aplikacija je namijenjena vlasnicima fitness centara, osobnim trenerima i menadžerima studija koji žele digitalizirati pregled usluga/rasporeda i proces rezervacija termina. Cilj je olakšati korisnicima pristup informacijama o treninzima i specijalnim ponudama te omogućiti brzo i jednostavno rezerviranje termina putem interneta.

## Tehnička specifikacija
Aplikacija je razvijena koristeći sljedeće tehnologije i alate:

Python + Flask: Flask se koristi kao osnovni web framework koji omogućava jednostavno definiranje ruta i logiku aplikacije.

Flask-WTF: Korišten je za rad s web formama, uključujući validaciju unosa podataka.

Jinja2: Predložak sustav koji omogućava dinamičko generiranje HTML stranica koristeći Python varijable i logiku.

Bootstrap: CSS framework za responzivni dizajn i stilizaciju sučelja, osiguravajući da aplikacija izgleda dobro na različitim uređajima.

HTML, CSS, JavaScript: Korišteni za izradu korisničkog sučelja i interaktivnost web stranica.

Werkzeug: Koristi se za sigurno rukovanje datotekama, uključujući upload slika (npr. za profile trenera ili promotivne pakete).

Aplikacija koristi princip modularnosti kroz definiranje različitih ruta u routes.py, formi u forms.py, te korištenje predložaka za generiranje HTML-a. Statički resursi poput CSS datoteka i slika pohranjeni su unutar static direktorija, dok se predlošci nalaze unutar templates direktorija.

### Zaključak
Ova aplikacija pruža jednostavno i efikasno rješenje za digitalno upravljanje rasporedom treninga i rezervacijama termina u fitness studijima, uz mogućnost administracije promotivnih ponuda putem intuitivnog administracijskog sučelja.
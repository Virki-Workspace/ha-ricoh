# Ricoh voor Home Assistant

*[English](README.md) · Nederlands · [Español](README.es.md)*

Lees en beheer Ricoh-printers en multifunctionals (printen, kopiëren, scannen, faxen) vanuit Home Assistant, zonder
browser. Werkt ook met dezelfde apparaten onder de namen **Savin, Lanier, Gestetner, Nashuatec, Rex-Rotary en Infotec**.
Losse documentscanners (de fi- en ScanSnap-series) worden niet ondersteund.

> Onafhankelijk gemeenschapsproject, **niet verbonden aan of goedgekeurd door Ricoh**. Gebruik op eigen risico; niet
> bedoeld voor professioneel of kritisch gebruik. Opent geen service- of fabrieksmenu's en stuurt nergens gegevens heen.
> Merknamen zijn van hun eigenaars. Lees **DISCLAIMER.md** (Engels) voor gebruik.

## Wat het doet

- **Status en voorraad:** status, toner per kleur in %, restonerfles, papier per lade (formaat en soort), tellers en
  statistieken per week of maand, firmware, geïnstalleerde opties en een afbeelding van het apparaat.
- **Meldingen met uitleg:** elke melding van de printer (papierstoring, papier op, klep open, toner bijna op of op,
  toner van een andere leverancier, restonerfles vol, monteur nodig) komt in *Aandacht nodig* en onder
  *Instellingen › Reparaties*, met wat je moet doen. De melding verdwijnt vanzelf als het probleem weg is.
- **Afdrukopdrachten:** de wachtrij en de laatste opdrachten (soort, document, wie, pagina's, resultaat); de huidige of
  alle opdrachten annuleren.
- **Beheer:** printer herstarten, testpagina of statusrapport afdrukken, het scherm van het bedieningspaneel bekijken.
- **Instellingen:** Bonjour, SSDP, SMB, slaaptimer, uitlogtijd en tijdserver als schakelaars en velden; andere
  instellingen via acties, altijd eerst met een voorvertoning.
- **Adresboek en gebruikers:** het adresboek bekijken en bijwerken, tellers en rechten per gebruiker.
- **Privacycontrole:** advies over DNS, tijdserver, aankondigingen op het netwerk en oude protocollen.
- **Printen vanuit Home Assistant:** tekst, PDF, PostScript of PCL rechtstreeks naar de printer (`ricoh.print`).

Zonder account werkt het lezen van status, voorraad en tellers. Voor instellingen, het adresboek, annuleren en
herstarten is het beheerdersaccount van de printer nodig.

De integratie is er in het Engels, Nederlands en Spaans; Home Assistant volgt de taal van de gebruiker.

## Installeren via HACS (aanbevolen)

[![Open je Home Assistant en toon de Ricoh-repository in de Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=Virki-Workspace&repository=ha-ricoh&category=integration)

De knop opent deze repository in de Marketplace van je eigen Home Assistant (versie 2026.11 of nieuwer). Kent Home Assistant de repository nog niet, voeg hem dan eerst toe zoals hieronder.

1. Open in Home Assistant **HACS** (in nieuwe versies **Marketplace**, onder Instellingen).
2. Kies rechtsboven **⋮ › Aangepaste repositories** (*Custom repositories*).
3. Plak `https://github.com/Virki-Workspace/ha-ricoh`, kies het type **Integratie** en klik op **Toevoegen**.
4. Zoek **Ricoh**, open het en klik op **Downloaden**.
5. Herstart Home Assistant (*Instellingen › Systeem › Herstarten*).
6. Ga naar *Instellingen › Apparaten en diensten › Integratie toevoegen*, zoek **Ricoh** en vul het adres van de printer
   in. Eén keer per printer. Het beheerdersaccount kun je later toevoegen via **⋮ › Opnieuw configureren**.

**Updates** verschijnen vanzelf onder *Instellingen › Updates*; na een update Home Assistant opnieuw starten.

## Goed om te weten

- Eén vermelding per printer, elk met een eigen account, opties en onderdelen.
- Instellingen die de printer van het netwerk kunnen halen (IP, DNS, DHCP, hostnaam) zijn bewust geen schakelaar;
  die wijzig je met `ricoh.set_settings`, dat eerst een voorvertoning laat zien.
- Elke wijziging komt met de naam van de gebruiker in het logboek (gebeurtenis `ricoh_settings_changed`).
- Telnet wordt niet gebruikt; de printer kan maar een paar beheersessies tegelijk aan en de integratie logt altijd uit.

Meer details en alle acties: [README.md](README.md) (Engels). Hoe de apparaten werken: **DEVELOPERS.md**. Alle pagina's
en velden per model: **PAGES.md**. Geteste modellen: **COMPATIBILITY.md**.

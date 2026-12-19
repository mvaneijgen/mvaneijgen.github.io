---
layout: tool-project
title: Text als digitaal kladblok en rekenmachine
description: Hoe laat je een kladblok meerekenen zonder de context van een berekening te verliezen? Bekijk een voorbeeld met uren, tarief en btw.
share_image: /img/work/text-case-1.jpg
share_alt: Text met een berekening van uren, tarief en btw
screen_alt: Op een donker schrijfvlak verschijnen groene uitkomsten direct achter de regels met bedragen en percentages.
---

Op een rekenmachine blijft na een paar stappen vaak alleen het eindbedrag over. In een kladblok wil ik ook nog kunnen zien hoe ik aan dat bedrag kwam. In Text staan de uitkomsten daarom op dezelfde regels als de berekening.

## Een offerte in vijf regels

Geef het aantal uren een naam met `hours = 12` en zet op de volgende regel `rate = €85`. Met `subtotal = hours * rate` kom je uit op €1.020. Bereken daarna de btw met `vat = 21% of subtotal` en het totaal met `subtotal + vat`. Pas het aantal uren aan om te zien wat die ene wijziging onderaan doet.

## Een tijdelijk werkblad

Hetzelfde schrijfvlak kun je gebruiken om een stukje JSON leesbaar te maken. Selecteer de tekst en kies Pretty-print JSON. Text werkt na installatie ook offline. Het kladblok bewaart je aantekeningen niet, dus kopieer wat je nodig hebt voordat je de pagina sluit of herlaadt.

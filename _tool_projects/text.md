---
layout: tool-project
title: Text als digitaal kladblok en rekenmachine
description: Reken een offerte na in Text en lees een Markdown-concept zonder dat lange webadressen de zinnen onderbreken. De oorspronkelijke tekst blijft intact.
share_image: /img/work/text-case-2.jpg
share_alt: Text met een berekening van uren, tarief en btw
screen_alt: Op een donker schrijfvlak verschijnen groene uitkomsten direct achter de regels met bedragen en percentages.
---

Op een rekenmachine blijft na een paar stappen vaak alleen het eindbedrag over. In een kladblok wil ik ook nog kunnen zien hoe ik aan dat bedrag kwam. In Text staan de uitkomsten daarom op dezelfde regels als de berekening.

## Een offerte in vijf regels

Geef het aantal uren een naam met `hours = 12` en zet op de volgende regel `rate = €85`. Met `subtotal = hours * rate` kom je uit op €1.020. Bereken daarna de btw met `vat = 21% of subtotal` en het totaal met `subtotal + vat`. Pas het aantal uren aan om te zien wat die ene wijziging onderaan doet.

## Een tekst teruglezen

Bij het teruglezen van een concept raak ik de draad kwijt als er midden in een zin een webadres van drie regels staat. Plak bijvoorbeeld `Bekijk [het overzicht](https://mvaneijgen.nl/work/).` in Text en kies **Read**. Je leest nu ‘Bekijk het overzicht.’ De woorden ‘het overzicht’ vormen de link.

De leesweergave zet de alinea’s in een smallere kolom en maakt van `## Boodschappen` een tussenkop. Met **Edit** of de escapetoets ga je terug naar dezelfde plek in de brontekst. Ook de opmaaktekens en het volledige webadres staan er nog.

## Een tijdelijk werkblad

Hetzelfde schrijfvlak kun je gebruiken om een stukje JSON leesbaar te maken. Selecteer de tekst en kies Pretty-print JSON. Text werkt na installatie ook offline. Het kladblok bewaart je aantekeningen niet, dus kopieer wat je nodig hebt voordat je de pagina sluit of herlaadt.

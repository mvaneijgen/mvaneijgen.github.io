---
layout: default
title: Over Mitchel van Eijgen
search_title: Ontwerp en code bij Studio Alloy
permalink: /about/
description: Hoe Mitchel van Eijgen bij Studio Alloy grafisch ontwerp en code combineert, van een interactieve kaart van Schotland tot webanimaties met GSAP.
---

<main class="case">
  <article class="case-story" markdown="1">
# {{ page.title }}

Ik ben grafisch ontwerper en webontwikkelaar in Haarlem. Bij Studio Alloy werk ik aan interactieve websites, animaties en webtools.

## Wanneer wordt een kaart een verhaal?

Voor [Verkenningen II](/work/verkenningen2/) kregen we veertien jaar aan reisgegevens uit Schotland. Je kunt op de kaart een route volgen, een dagboek lezen of de reizen vergelijken. De manier waarop je door de gegevens bladert, bepaalt welk verhaal je leest.

Ik studeerde grafisch ontwerp aan de Hogeschool voor de Kunsten Utrecht. Typografie en code komen ook samen in mijn [webtools](/work/). Met [Text](/work/text/) kun je bijvoorbeeld een opgemaakte tekst bewerken en als Markdown kopiëren.

## Zelf aan de slag

In mijn [Engelstalige tutorials](/blog/) kun je de voorbeelden in CodePen aanpassen. Probeer bijvoorbeeld hoe je met [GSAP en ScrollTrigger kaarten op elkaar stapelt](/blog/gsap-stacking-cards/).

Heb je een project in gedachten? [Neem contact op](/contact/).
  </article>
</main>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "ProfilePage",
  "url": {{ page.url | prepend: site.url | jsonify }},
  "mainEntity": {
    "@type": "Person",
    "@id": "{{ site.url }}/#person",
    "name": {{ site.name | jsonify }},
    "url": "{{ site.url }}/",
    "jobTitle": "Grafisch ontwerper en webontwikkelaar",
    "worksFor": { "@type": "Organization", "name": "Studio Alloy", "url": "https://at-alloy.nl/" }
  }
}
</script>

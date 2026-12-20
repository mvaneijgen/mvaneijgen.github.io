---
layout: post
lang: en
title: "Animating masks and clip paths with GSAP"
date: 2023-12-09 15:03:24 +0000
description: "Animate a CSS polygon, scale an SVG clip path to fit an HTML image, and use an SVG mask for soft edges. Try the shapes in Clip / Path."
image: gsap-masks-and-clip-paths.jpg
screen_alt: "A triangle morphing into a rectangle with four matching control points."
share_image: /img/blog/gsap-masks-and-clip-paths-1.jpg
share_alt: "Animating masks and clip paths with GSAP — A triangle morphing into a rectangle with four matching control points."
forum: https://gsap.com/community/forums/topic/39260-animating-masks-with-gsap-clippath-clip-path-svg-mask/
---

I want to reveal a photo through a shape. Sounds simple enough. Then the photo comes from a CMS, the designer sends me an SVG and the image changes size at every breakpoint. Where do I put the mask?

I usually start with two questions. Do I need a soft edge? And can I put the image inside the SVG?

## Put the image inside the SVG

When I control the whole illustration, the simplest setup is often to put the image and the mask in the same SVG. In a luminance mask, white reveals the image, black hides it and grey gives you everything in between.

~~~html
<svg viewBox="0 0 800 500" role="img" aria-label="A wave at sunset">
  <defs>
    <mask id="reveal">
      <circle id="aperture" cx="400" cy="250" r="0" fill="white" />
    </mask>
  </defs>
  <image href="/wave.jpg" width="800" height="500"
         mask="url(#reveal)" />
</svg>
~~~

Use your own image and description. With inline SVG, GSAP can animate the radius directly.

~~~js
gsap.to("#aperture", { attr: { r: 475 }, duration: 1 });
~~~

Why 475? The distance from the centre to a corner is about 472 units. At 400, you'd still see the corners missing. For a softer reveal, try filling the circle with a white-to-black radial gradient.

{% include pen.html id="xxMBVqX" title="Reveal an image inside an SVG mask" %}

## Animate a CSS polygon

If I'm happy with a hard edge and the photo is already an HTML image, I'll often reach for CSS `clip-path`. I used [Clippy](https://bennettfeely.com/clippy/) to draw the polygons in my original experiments. You can also use my [Clip / Path editor](https://clip-path.mvaneijgen.nl/) to add a morph step and move the points.

Here's the bit that used to catch me out. I want a triangle to become a rectangle. How many points should my triangle have? **Four.**

~~~js
gsap.fromTo(".photo", {
  clipPath: "polygon(50% 0%, 50% 0%, 100% 100%, 0% 100%)"
}, {
  clipPath: "polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%)",
  duration: 1,
  ease: "power2.inOut"
});
~~~

The first two points start on top of each other. Pull them apart and you have a rectangle. Both strings have the same number of coordinates in the same order. I even put the percentage sign on every zero. That gives GSAP matching values to interpolate.

{% include pen.html id="MWLxyPp" title="Animate matching polygon points" %}

If the shape folds over itself halfway through, check which corner you're calling point one and whether you're going clockwise in both shapes.

## Fit an SVG clip path to an ordinary image

What if the shape has curves? This is one of those tricks that sounded really weird to me the first time I saw it. Imagine drawing your entire shape in a square just one unit wide and one unit high.

~~~html
<svg width="0" height="0" aria-hidden="true">
  <defs>
    <clipPath id="arch" clipPathUnits="objectBoundingBox">
      <path d="M0 1 V.5 A.5 .5 0 0 1 1 .5 V1 Z" />
    </clipPath>
  </defs>
</svg>
<img class="portrait" src="/wave.jpg" alt="A wave at sunset">
~~~

~~~css
.portrait {
  clip-path: url(#arch);
}
~~~

`objectBoundingBox` does the magic. A point at `.5 .5` lands in the centre of the element, whatever its size. The SVG itself doesn't need to be one pixel wide. It's the **coordinates** that run from zero to one. Width and height scale independently, so try changing the aspect ratio of the image.

{% include pen.html id="jOdJGQq" title="Scale a clip path with the HTML element" %}

I learnt this from [Dave Smyth's explanation of clip-path scaling](https://davesmyth.com/clip-path-scaling). Jack shared a [normalizePath helper in the forum discussion]({{ page.forum }}#comment-198711) for converting an existing path into that coordinate system. When I needed this on a project, I went straight back to his reply.

{% include pen.html id="VwObeme" title="Try Jack’s helper on a custom path" %}

## One more, because this is fun

At first glance, this last example looks like a lot of different animations. Have a look at the stagger. It's the same animation applied to several simple shapes at slightly different times.

{% include pen.html id="bGQjVxq" title="Stagger the reveal across multiple clip paths" %}

For more detail, I like Motion Tricks' guides to [SVG masks and clip paths](https://www.motiontricks.com/svg-masks-and-clippaths/) and [getting points out of Illustrator](https://www.motiontricks.com/organic-morphing-getting-needed-points-from-adobe-illustrator/). If you'd rather watch, try [the ripple mask effect](https://www.youtube.com/watch?v=96-QZgAzqT4) or [Easy SVG Masking](https://www.youtube.com/watch?v=pqjVi4Wn_F4).

Happy tweening!

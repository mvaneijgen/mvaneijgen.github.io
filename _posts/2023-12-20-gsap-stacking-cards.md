---
layout: post
lang: en
title: "Stacking cards with GSAP and ScrollTrigger"
date: 2023-12-20 13:59:44 +0000
description: "Stack cards in one CSS Grid cell, animate them with a single GSAP tween, then let ScrollTrigger control the timeline."
image: gsap-stacking-cards.jpg
screen_alt: "Five numbered cards sliding into a stack in one CSS Grid cell."
share_image: /img/blog/gsap-stacking-cards-1.jpg
share_alt: "Stacking cards with GSAP and ScrollTrigger — Five numbered cards sliding into a stack in one CSS Grid cell."
forum: https://gsap.com/community/forums/topic/39367-scrolltrigger-stacking-cards-animation-logic-to-create-any-effect-yes-even-yours/
---

The first card can stay where it is. The second one needs to move up the height of the first. The third one needs to move up the height of the first *and* the second. Now somebody changes the copy on card two. Are we going to measure all of that again?

I see this question a lot on the GSAP forums. My favourite part of the solution is that I haven't written a line of JavaScript yet. If you've got two minutes, [Cassie's video](https://www.youtube.com/watch?v=l-Cw6PncvxE) is a great place to start.

## Put the cards where you want them to end up

Here's the starting point. Five cards, one below the other. Try narrowing the window until a line of text wraps.

{% include pen.html id="MWxgOLa" title="Five cards in normal document flow" %}

What if we turn the problem around? I know exactly where I want all five cards to end up. I'll put them there with CSS.

~~~css
.cards {
  display: grid;
}

.card {
  grid-area: 1 / 1;
}
~~~

All the cards occupy the same cell. The nice thing about Grid here is that even the card you can't see still contributes to the height of the row. Try making the middle card the tallest one.

{% include pen.html id="NWJKagv" title="All five cards in one grid cell" %}

In a real project, I like Cassie's idea of adding the stacking styles when the JavaScript runs. That way, if the script never loads, you can still read all five cards. You can also leave them in that original list for people who prefer reduced motion.

## One tween will do

Now I can use a `.from()` tween. The browser has already worked out the destination. I only have to tell GSAP where the cards come from.

~~~js
const cards = gsap.utils.toArray(".card");
const tl = gsap.timeline();

tl.from(cards.slice(1), {
  yPercent: 110,
  duration: 1,
  stagger: 1,
  ease: "none"
});
~~~

I leave the first card alone. Each of the other four starts just over its own height below its final position. A duration of one second and a stagger of one second mean one card finishes as the next starts. Try changing just the stagger to `0.5`.

{% include pen.html id="poYzaJW" title="Bring the cards into the stack with one tween" %}

## “Yeah, but my effect is different”

You want to see a bit of each card sticking out at the top? Give each one a slightly different resting position **before** creating the tween.

~~~js
gsap.set(cards, { y: i => i * 12 });
~~~

That's twelve pixels of extra offset per card. Leave room below the stack for the last offset. Swap axes and the same idea works sideways.

{% include pen.html id="ExMYQyO" title="Leave the edges of the cards visible" %}

Oh, you want them to scale as well? I'll throw in a bit of perspective and rotation for free. Compare the HTML and CSS in these two Pens. That's the bit I want you to take away from this.

{% include pen.html id="MWxgQbV" title="Add scale, rotation and perspective" %}

## Wait, where's ScrollTrigger?

Exactly! If the wrong card moves first when I press play, I can fix that without scrolling up and down the page fifty times.

Once the animation works, connect the timeline above to the scrollbar. Load GSAP and ScrollTrigger first.

~~~js
gsap.registerPlugin(ScrollTrigger);

ScrollTrigger.create({
  trigger: ".cards",
  animation: tl,
  start: "top top",
  end: () => "+=" + innerHeight * (cards.length - 1),
  pin: true,
  scrub: true
});
~~~

Here each transition gets one viewport height of scrolling. GSAP's default `power1.out` ease gives a tween a nice finish when it plays by itself. With a scrubbed animation, I often prefer `ease: "none"`. Move the scrollbar halfway through a transition and the card moves halfway too.

{% include pen.html id="gOEYewo" title="Scrub through the stack with ScrollTrigger" %}

I've collected [more variations on CodePen](https://codepen.io/collection/MgeOjK). Pick one and see if you can work out which part is positioning the cards and which part is moving them.

Want a button that takes you straight to card three? That's [where timeline labels come in](/blog/gsap-scrolltrigger-scrollto/). If you want one card per swipe, [try Observer](/blog/gsap-observer/).

Happy tweening!

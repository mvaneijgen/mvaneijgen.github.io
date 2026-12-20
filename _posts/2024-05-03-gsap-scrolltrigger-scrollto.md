---
layout: post
lang: en
title: "Scroll to a point in a GSAP timeline"
date: 2024-05-03 13:29:50 +0000
description: "Make a button scroll to the third card in a pinned section. Use ScrollTrigger labels and ScrollToPlugin to keep it working when the layout changes."
image: gsap-scrolltrigger-scrollto.jpg
screen_alt: "A playhead at the third card, halfway along a five-card timeline."
share_image: /img/blog/gsap-scrolltrigger-scrollto-1.jpg
share_alt: "Scroll to a point in a GSAP timeline — A playhead at the third card, halfway along a five-card timeline."
forum: https://gsap.com/community/forums/topic/40643-scrolltrigger-scrollto-specific-point/
---

You've built a lovely pinned animation. Now somebody asks for a button that takes them straight to card three. Easy, right? You scroll to the third card. Except all five cards sit on top of each other.

The useful question is *when* card three is in view. Once we know that, ScrollTrigger can tell us where to scroll.

## Get the animation working first

I'm using the same idea as in [my stacking cards tutorial](/blog/gsap-stacking-cards/). Card one is already visible. That leaves four transitions. Play the animation and pause it when the third card has finished moving.

{% include pen.html id="WNWqEYx" title="Play the timeline without scrolling" %}

Now pin the section and scrub through those four transitions. Give each one a viewport height of scroll distance.

{% include pen.html id="OJGevrB" title="Connect the timeline to ScrollTrigger" %}

## Try a number you know is wrong

Load GSAP, ScrollTrigger and [ScrollToPlugin](https://gsap.com/docs/v3/Plugins/ScrollToPlugin/). Try this on a page that's tall enough to scroll.

~~~js
gsap.registerPlugin(ScrollTrigger, ScrollToPlugin);

gsap.to(window, {
  scrollTo: { y: 1000 },
  duration: 1
});
~~~

Click the button twice. Do you end up at 2,000 pixels? Nope. Both times, you're asking for a position 1,000 pixels from the top of the page. That little detail is going to bite us in a minute.

{% include pen.html id="JjVQOyK" title="Scroll to 1,000 pixels" %}

If our pin starts at the top of the page, the first transition finishes after one window height. The second finishes after two. So `window.innerHeight * 2` should get us to card three.

{% include pen.html id="PwoPrqG" title="Land on the third card" %}

Great! Now add a full-screen introduction above the cards. Why are we looking at card two?

## Include the start of the pin

We've used up a whole window height just getting to the animation. Luckily, ScrollTrigger has already measured that distance. Here's the calculation inside the button's click handler, assuming `tl` is our scrubbed timeline.

~~~js
const st = tl.scrollTrigger;
const y = st.start + window.innerHeight * 2;
gsap.to(window, { scrollTo: { y }, duration: 1 });
~~~

Read `st.start` when you click. ScrollTrigger updates the start and end on refresh. If the end depends on the window height, use a function such as `end: () => "+=" + innerHeight * 4` so it gets measured again too.

{% include pen.html id="BaEgwoz" title="Account for the content above the pinned section" %}

## Let the timeline do the maths

What happens if I change the duration of the first tween? Or I want to hold card two a little longer? I'd much rather give the moment I care about a name.

Here's a complete example for the five stacked cards and a button with `id="third"`. Each label goes **after** the tween that brings its card into view.

~~~js
const cards = gsap.utils.toArray(".card");
const tl = gsap.timeline({
  defaults: { ease: "none" },
  scrollTrigger: {
    trigger: ".cards",
    start: "top top",
    end: () => "+=" + innerHeight * (cards.length - 1),
    scrub: true,
    pin: true
  }
});

tl.addLabel("card1");
cards.slice(1).forEach((card, i) => {
  tl.from(card, { yPercent: 110 })
    .addLabel("card" + (i + 2));
});

document.querySelector("#third").addEventListener("click", () => {
  const y = tl.scrollTrigger.labelToScroll("card3");
  gsap.to(window, {
    scrollTo: { y, autoKill: true },
    overwrite: "auto",
    duration: 0.8
  });
});
~~~

Change one tween's duration and try again. The button still takes you to the end of the right tween. For a Next button, get the name from `tl.nextLabel()` first. Check that you got a label back before calling `labelToScroll()`.

{% include pen.html id="gOyNeqj" title="Scroll to the next label" %}

## What if I don't have labels?

For a point halfway through the scroll range, I can use `st.start + (st.end - st.start) * 0.5`. Swap `0.5` for any progress value between zero and one. Halfway through the timeline only means the third card is in place if that's how you've timed it.

{% include pen.html id="LEYpKGw" title="Scroll to a progress value" %}

Jack shared two handy helpers in the forum discussion. Use [getScrollLookup](https://gsap.com/docs/v3/HelperFunctions/helpers/getScrollLookup/) to look up an element in a pinned sequence or [getScrollPosition](https://gsap.com/docs/v3/HelperFunctions/helpers/getScrollPosition/) to find a particular tween.

{% include pen.html id="ogNjreg" title="Look up an element in a pinned container" %}

{% include pen.html id="poBXLKX" title="Try the full scroll navigation" %}

The way I decide is simple. If the brief says “halfway”, I'll use progress. If it says “when that card finishes moving”, I'll put a label there.

Happy tweening!

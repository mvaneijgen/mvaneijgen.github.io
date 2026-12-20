---
layout: post
lang: en
title: "Step through a timeline with GSAP Observer"
date: 2024-07-12 15:09:48 +0000
description: "Play one part of a GSAP timeline per scroll gesture. Add labels, step forwards and backwards, and hand control back to the page."
image: gsap-observer.jpg
screen_alt: "Three stops on a timeline with a different card movement between each label."
share_image: /img/blog/gsap-observer-1.jpg
share_alt: "Step through a timeline with GSAP Observer — Three stops on a timeline with a different card movement between each label."
forum: https://gsap.com/community/forums/topic/41263-use-any-timeline-as-a-step-through-on-scroll-using-the-observer-plugin/
---

“I want to scroll once and have the whole animation play. Then I want to scroll again and have the next bit play.” I see this a lot on the GSAP forums. The word *scroll* makes it very tempting to reach for ScrollTrigger straight away.

Here's the question I ask. If I stop moving my finger halfway through a swipe, should the card stay halfway across the screen? If so, [scrub the timeline with ScrollTrigger](/blog/gsap-stacking-cards/). If the card should finish its journey, I'd look at [Observer](https://gsap.com/docs/v3/Plugins/Observer/).

## Start with the animation you actually want

This is the GreenSock demo from the Observer docs. Have a play with it. Each slide uses the same transition, which makes the next slide fairly easy to work out.

{% include pen.html id="XWzRraJ" owner="GreenSock" title="GreenSock’s original Observer example" %}

But what if the second card flies in from the left, the third drops down and the fourth does something completely different?

As with everything in GSAP, I start with a timeline. Here are five cards coming in from different directions. Look at what's **between** the tweens.

{% include pen.html id="oNrXZEp" title="Play the five-card timeline and find the labels" %}

## Tell GSAP where to stop

Here's a smaller version. Put three cards in the same grid cell, leave the first one visible and add a label at every point where you want to stop. Include the starting position so you've got somewhere to go back to.

~~~js
const tl = gsap.timeline({ paused: true });

tl.addLabel("first")
  .from(".second", { xPercent: -110 })
  .addLabel("second")
  .from(".third", { yPercent: 110, rotation: 12 })
  .addLabel("third");
~~~

Try `tl.tweenTo("second")`. Now try `tl.tweenTo("first")`. That's the whole trick. I can put as many tweens as I like between those two labels. The controls stay exactly the same.

## Use the same controls for buttons and gestures

For this example, the cards live inside `.deck`, with Previous and Next buttons just outside it. Load GSAP and Observer, then add this below the timeline.

~~~js
gsap.registerPlugin(Observer);

let movement;

function step(direction) {
  if (movement?.isActive()) return;

  const label = direction > 0
    ? tl.nextLabel()
    : tl.previousLabel();

  if (label) movement = tl.tweenTo(label);
}

document.querySelector("#next").onclick = () => step(1);
document.querySelector("#prev").onclick = () => step(-1);

Observer.create({
  target: ".deck",
  type: "wheel,touch,pointer",
  wheelSpeed: -1,
  tolerance: 12,
  preventDefault: true,
  onUp: () => step(1),
  onDown: () => step(-1)
});
~~~

The tween returned by `tweenTo()` moves the playhead. That's the tween I check before accepting another step. Try removing that check and giving your trackpad a good flick. One gesture can send a surprising number of events.

`wheelSpeed: -1` makes scrolling down with the wheel agree with swiping up. The tolerance filters tiny movements. A long trackpad gesture can still outlast a short tween. If you need one step per gesture, also wait for Observer's `onStop` before accepting another one.

{% include pen.html id="KKjpWep" title="Step between labels in either direction" %}

## How do I get out again?

The example above is for a dedicated deck. With `preventDefault` enabled, a deck covering the viewport can trap visitors. On a longer page, enable Observer only while the section is active. When there's no next label, disable the observer and move beyond the pin so normal scrolling can take over. Do the same at the first label when travelling backwards.

{% include pen.html id="dyBovjm" title="Pin the section, then release it after the last label" %}

That last Pen shows the forward hand-off. For the return trip, enter from below at the final label and test both boundaries with a mouse and a trackpad. Keep the buttons usable from the keyboard. For reduced motion, you can jump straight to a label with `tl.seek(label)`.

If you also want a link that takes someone to a particular point in a scrubbed animation, [here's how I use ScrollToPlugin](/blog/gsap-scrolltrigger-scrollto/).

Happy tweening!

---
layout: post
lang: en
title: "Stop optimising your GSAP code"
date: 2024-02-16 13:40:48 +0000
description: "I wrote 200 lines of animation code before I could write 50. Follow four CodePen forks to see where the loop finally made sense."
image: stop-optimising-your-code.jpg
screen_alt: "Four versions of the same animation, from handwritten tweens to a loop."
share_image: /img/blog/stop-optimising-your-code-1.jpg
share_alt: "Stop optimising your GSAP code — Four versions of the same animation, from handwritten tweens to a loop."
forum: https://gsap.com/community/forums/topic/39906-stop-optimising-your-code/
---

Stop optimising your code **before it even works**. I have to preface this by saying I do this all the time. Being able to recognise it just helps me get out of it a little quicker.

“How do I do this in a loop, except for the third item, and then the last two need to go at the same time?”

As soon as I hear myself asking a question like that, I take a step back. What do I actually want the third item to do?

## Write it out. Yes, by hand.

We've all learnt “Don't Repeat Yourself”. I'm perfectly happy repeating myself for a bit if it helps me figure out what I'm building.

Say I've got five items. The first two slide in, the third one spins and the last two arrive together. I'll happily start here.

~~~js
const items = gsap.utils.toArray(".item");
const tl = gsap.timeline();

tl.from(items[0], { x: -100 })
  .from(items[1], { x: -100 })
  .from(items[2], { rotation: -180 })
  .from(items[3], { x: -100 })
  .from(items[4], { x: -100 }, "<");
~~~

That little `"<"` puts the last tween at the start of the previous one. Now I can play it. Did I mean for the last two to finish together? Should the third one start a little earlier? I find those questions much easier to answer when I can see something moving.

If there are a hundred items, I'll take the first five and whichever one is giving me trouble. I don't need to type out a hundred tweens to find out if my idea works.

## Four forks of a real project

This is why I love working in CodePen. I can leave the rest of the project alone, get rid of the framework errors for a minute and concentrate on one animation. When I want to try something, I fork the Pen.

Here's one where I genuinely thought, “I don't even know how this would work!” More than a hundred lines of animation code and I was nowhere near finished.

{% include pen.html id="YzgVKRo" title="First attempt, with the tweens written out by hand" %}

I forked it and swapped some fixed values for values I could calculate. I was still writing out each tween. If you're counting lines, it's getting worse!

{% include pen.html id="gOEWYZp" title="Second attempt, replacing fixed values" %}

By version three, the animation did what I wanted. There was still some fine-tuning to do, but all the logic was there. About two hundred lines of it.

{% include pen.html id="dyrRrvL" title="Third attempt, with the timing in place" %}

This is the fork I'd keep open in a second window. Now I have something I can compare the next version with.

## Now I can see the loop

Back to the little five-item example. I can group the first pair with a stagger, leave the spin alone and target the last two together.

~~~js
const tl = gsap.timeline({ defaults: { duration: 0.5 } });

tl.from(items.slice(0, 2), { x: -100, stagger: 0.5 })
  .from(items[2], { rotation: -180 })
  .from(items.slice(3, 5), { x: -100 });
~~~

In the actual project, I could move the repeating parts into a loop. That brought it down to roughly fifty lines. Have a look at the JavaScript in the last two Pens, then play the animations side by side.

{% include pen.html id="abMwMYP" title="Fourth attempt, moving the repetition into a loop" %}

The useful part of those two hundred lines was finding out *which* fifty I wanted to keep. Had I started with the loop, I'd have been debugging my guess about the animation at the same time as the animation itself.

I use [GSDevTools](https://gsap.com/docs/v3/Plugins/GSDevTools/) to scrub back and forth over the bit that doesn't feel right. And when I inevitably break something, there's always the previous fork.

I follow the same process when [stacking cards with ScrollTrigger](/blog/gsap-stacking-cards/). First get the cards in the right place. Then make them move. Then worry about the scrollbar.

Happy tweening!

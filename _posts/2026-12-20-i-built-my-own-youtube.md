---
layout: post
lang: en
title: "I built my own YouTube"
date: 2026-12-20 11:44:00 +0100
description: "I built my own YouTube feed with RSS and creator newsletters. Now I can see every upload from my subscriptions and skip Shorts, live streams and breaking news."
image: my-youtube.jpg
screen_alt: "A mint-green TV with a play button and an orange RSS icon beside it."
share_image: /img/blog/my-youtube-1.jpg
share_alt: "I built my own YouTube. A mint-green TV and an orange RSS icon."
---

There are two buttons on YouTube I’d quite like to work.

“Subscribe” and “Not interested”.

I’d open YouTube, scroll past a “Breaking News” banner I’d already told it I wasn’t interested in, scroll past a bunch of Shorts I couldn’t care less about and somehow still miss a video from a channel I was subscribed to.

So I built my own YouTube.

Well, the feed at least.

Did you know every YouTube channel has its own feed? Replace `CHANNEL_ID` in this URL with the channel’s ID, pop it into your favourite RSS reader and you’ll see new videos as they’re published.

```text
https://www.youtube.com/feeds/videos.xml?channel_id=CHANNEL_ID
```

I gathered the feeds of all the channels I’m subscribed to and built a little interface to browse them. I don’t care much for live streams either, and even with some of my favourite creators there are entire topics I’m happy to skip. I can filter those out now.

There was one small problem. If I only ever see videos from people I’m already subscribed to, how do I find anyone new?

Turns out a few of the creators I follow send out newsletters in which they shine a light on other creators. So I added those to my feed as well. I’m quite curious to see who the people I watch are watching.

I split the whole thing into sections and picked which creators go in each one. You could call them custom feeds.

Two months later, guess what showed up on YouTube?

Custom feeds.

Great minds think alike…?

The best bit is I get to see everything my subscriptions publish and decide for myself what to skip. No more slop in my feed. No more “Breaking News”.

I’m now rating everything I watch in the hope that I can figure out my own recommendation algorithm, because whatever Google’s doing isn’t it.

Oh, and I built my own player too. But let’s keep that between us 😉

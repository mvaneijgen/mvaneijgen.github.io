---
layout: post
lang: en
title: "What did you build for your home server?"
date: 2026-12-20 09:45:00 +0100
description: "My old office PC runs two apps I made at home. One remembers visitors’ number plates. The other turns six months of family videos into a mashup."
image: home-server.jpg
screen_alt: "An illustration of a mint-green office PC beside a smiling cloud and a potted plant."
share_image: /img/blog/home-server-1.jpg
share_alt: "What did you build for your home server? An old office PC next to a smiling cloud."
---

The cloud is just someone else’s computer that’s on 24/7, right? So when I came across an old office PC, I figured, why not run my own?

It’s nothing special. It’s got 8 GB of RAM. I added a 1 TB hard drive and it now lives in my house. It can reach the internet, but you can’t reach it from the public internet.

I first got the idea when we rented a dedicated server for work. We had a very specific use for it, but as soon as we had the thing, the gears started turning. Hang on, this computer is on all the time. I could write a little script that checks if all our clients’ websites are still online!

I’ve read quite a few of those “What’s running on my home server?” posts. My list will look pretty familiar. Immich, Mealie, FreshRSS, n8n, Home Assistant…

What I’d much rather know is what you’ve made yourself. I’ll go first.

## What’s your number plate again?

I used to have this great iPhone app called Launch Center Pro. I’d set up a bunch of buttons to open URLs and run scripts from my phone. There were a few things I wanted to customise that I couldn’t, and the backup feature hadn’t worked for me in years.

When I got a new phone I found myself trying out some fairly shady apps to get the data off my old one. At some point I thought, what am I doing? These are links. Why can’t this be a website?

So I built **Launcher**, a little progressive web app I can add to my home screen. I made sure it works offline, too. I’d quite like to be able to get at my loyalty cards when I’m standing at the till with no reception.

Oh, right. It does loyalty cards now. I can share those with my partner as well.

And then I added a button for your number plate.

To register someone for visitor parking where we live, I have to enter their number plate in an app. The app forgets it. So do I.

Now I save it in Launcher. When you come over, I tap your number plate. Launcher copies it to the clipboard and opens the parking app. I hit paste.

That’s the whole feature. I love it.

My copy of Launcher lives on that PC at home. I could have made the whole thing public, but then I’d have to figure out user accounts, logins and how to keep everyone’s data safe. All so I can paste your number plate into another app.

You can [try a demo of Launcher](https://launcher.mvaneijgen.nl/) with made-up shortcuts and cards.

## More Seconds Everyday

Twice a year my partner and I sit down and make a mashup of the videos we’ve taken over the past six months. It’s so much fun to see what you’ve been up to. We’ve got about ten years’ worth of these now.

We used to make them with 1 Second Everyday (1SE). I backed it on Kickstarter before it even came out!

Over the years they added features I didn’t particularly care for and put some of the ones I did use behind a paywall. I found the limit on render quality especially odd given that my phone was doing all the rendering.

But the thing that annoyed me most was something you’d probably only notice if you had ten years’ worth of these videos. They kept changing the design of the bits of interface that end up *in the video*. So when we watch a few mashups back to back, we also get a little history of the design of 1SE.

I’d quite like to pick a design once and leave it alone.

So I built my own and aptly named it **More Seconds Everyday**.

It hooks into Immich, pulls in all our videos and lines them up for us. We just pick the bit of each clip we want to keep. In 1SE we’d get a second, or a second and a half. If we wanted more, we had to pay extra.

Sometimes you need that little bit more. Try getting a baby to say her first word in a second and a half. And you want to keep the bit where she’s thinking about it, too.

You can also adjust the volume of each clip individually. This turns out to be quite handy when you go from a concert to your baby’s first words. One’s considerably louder than the other.

Although now that she’s a bit older, I’m not so sure which one. xD

If I’d stopped at “I run Immich”, you’d have missed my favourite thing we do with it.

So, what have you built that runs on your home server? What’s your equivalent of the number plate button?

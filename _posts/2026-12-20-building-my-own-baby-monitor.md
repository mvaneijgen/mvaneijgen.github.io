---
layout: post
lang: en
title: "Building my own baby monitor with an old phone and WebRTC"
date: 2026-12-20 08:55:00 +0100
description: "Why should video leave the house to get to the next room? I built a baby monitor with an old phone, two browsers and WebRTC."
image: baby-monitor-viewer-2.jpg
screen_alt: "The monitor shows a blurred view of an empty cot, with controls to rotate the video, talk and open picture-in-picture."
share_image: /img/blog/baby-monitor-2.jpg
share_alt: "Building my own baby monitor with an old phone and WebRTC. The monitor displays a softly blurred, AI-generated nursery with an empty cot."
meta: "The screenshots use an AI-generated nursery scene."
---

I rarely need a baby monitor, but the few times I did, I kept wondering why the video had to leave the house to get to the next room.

The camera’s in my house. The screen’s in my house. Sending footage of my sleeping baby to somebody else’s computer somewhere, only for them to send it straight back to me, felt weird.

I vaguely remembered there was a way to stream video directly from one browser to another. Could I use that to build my own baby monitor?

## One website, two buttons

Old phones are great for this. They’ve got a camera, a microphone, Wi-Fi and a browser. I open the page on an old phone and tap **Use as camera**. That’s the baby’s end of the video call sorted.

On my laptop I open the exact same page and tap **Use as monitor**.

<a href="/img/blog/baby-monitor-camera-2.jpg"><img src="/img/blog/baby-monitor-camera-2.jpg" width="1200" height="675" style="height: auto" loading="lazy" alt="Camera view on the old phone, with one viewer connected and a large Make screen black button."></a>

My favourite button on the camera side is **Make screen black**. I’ve gone to all this trouble to see if the baby’s asleep. The last thing I need is a phone lighting up the room. One tap hides the picture and controls while the camera keeps streaming. Tap anywhere to bring them back.

## Does the video stay in the house?

The thing I was trying to remember is called [WebRTC](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API). The bit I wanted to figure out was how the two browsers find each other in the first place.

I use [Tailscale](https://tailscale.com/) to keep the page on my private network. A small server passes messages between the browsers so they can agree on how to connect. That part is called *signalling*. Once the browsers have a direct connection over my home Wi-Fi, the audio and video travel straight from the phone to the laptop.

If they can’t connect directly, the encrypted stream can go through a relay. So I put the connection type in the **More** menu. I can check which route WebRTC picked.

<a href="/img/blog/baby-monitor-settings-2.jpg"><img src="/img/blog/baby-monitor-settings-2.jpg" width="1200" height="675" style="height: auto" loading="lazy" alt="Monitor settings showing Direct connection below the Flip, Reset, Low light and Audio only buttons."></a>

## The room’s upside down

The first time the monitor connected for these screenshots, the picture came through upside down. Two taps on the rotate button put it the right way up. No need to go back into the room and fiddle with the phone.

That’s what I like about building both ends. I get to decide which buttons I want within reach, what goes in a menu and how much space I set aside for ads.

None. That one was easy.

P.S. In 2015 I wrote about [getting my iPad screen onto my laptop without asking a client for their Wi-Fi password](/blog/Local-Airplay/). Apparently I’ve spent over a decade figuring out how to get a picture from one device to another one a few metres away.

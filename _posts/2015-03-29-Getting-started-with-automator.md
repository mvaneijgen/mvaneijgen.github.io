---
layout: post
title:  "Getting started with Automator"
author: Mitchel van Eijgen
date:   2015-03-29 16:41:48
categories: General
filter: Image
image: automator.jpg
embed:
color: ddd
---

I have been a Mac user for more than five years, but only recently did I start tinkering around with Automator. There were some recurring tasks that I did often and that took me some time to set up. The one that took the most time was setting up project folders for new projects.

There are a few basic files/folders we create with every project, like “Submitted”, “Preview” and a folder called “old”. We have also created a template file with every social media avatar/banner size. It happend more often than I like to admit that I dragged over the asset files and forgot to copy them. So later, when we wanted to create a new folder, the files were gone and we had to reconstruct them from other files.

Another tedious task was getting the client’s initials and the date of the start of the project in the file name. This process took only a minute or so, but there was too much room for error and it was just not fun.

<!--more-->

We already played around a lot with [IFTTT](http://ifttt.com) and saw the potential of automating your workflow for a lot of clients of ours. So this got us thinking about the built-in application Automator that comes with every Mac. This is an amazing GUI app that lets you create fairly powerful applications with just a few drag and drops.

The only thing is, you need a stepping stone to help you get started to see the great potential. It really helps to just browse through every action that is built into the library and try some things out that seem interesting. So that is what we did.

In a few minutes, we had a simple workflow that copied our asset files/folders to a place we wanted. We built this workflow out more and more and turned it into a ‘service’ (a service is an action you can connect to the right-click menu of your Mac).

Now, if we want to create a new project folder, we navigate to the client folder > right-click the client folder > go to Services > click “New project folder”. The service will prompt us for a project name and create a folder with all our assets named `[project name]_MMYY_[client initials]`.

Now, when we get a task that we do often, we try to keep Automator in the back of our heads to see if we can make things easier on ourselves. The ‘Create project folder’ task was our stepping stone to get familiar with Automator and it has been a great eye opener.

Just recently we got a project redesigning a client’s website and we had to manually download all the source images from the webpage, which was a tedious task. Right-clicking all the images, saving them at the desired location... And there were a lot more pages to go.

Then it hit me on page five. What if I get the open webpage from Safari and let Automator look for all the linked images and then store them in a folder named the same as the title of the page?

Just humor me. Next time you get a tedious task and are wondering if you could automate it, open Automator and try to create something. It will open up a whole new world to you.

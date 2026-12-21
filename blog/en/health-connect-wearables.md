---
layout: post
title: "Reading sleep through Health Connect: each device gives you different data"
date: 2026-12-21
lang: en
alt_url: /blog/ko/health-connect-wearables/
description: "I wore an Oura Ring, a Fitbit, and a Garmin together and opened what piled up in Health Connect. One device writes heart rate every 3 seconds, another every 5 minutes, and one writes no HRV at all. None of the companies' own scores came through."
permalink: /blog/en/health-connect-wearables/
---

These days I sleep wearing several devices at once: an Oura Ring, a Fitbit, a Garmin, and an Apple Watch.

Building a sleep app made me more curious about the shape in which records land in Health Connect than about what each device measures. Other apps can only read what Health Connect was given. "Heart rate" arriving every 3 seconds and "heart rate" arriving every 5 minutes are very different raw materials.

**The short version first.**

- **Fitbit gives the densest, broadest data.** Heart rate arrives every 3 seconds, day and night, and it was the only one writing skin temperature. HRV, though, is a single number per night.
- **Oura is strong on overnight HRV and sparse on the rest.** HRV arrives every 5 minutes through the night, but heart rate is also every 5 minutes and almost only during sleep. Steps come as one daily total.
- **Garmin writes heart rate every 2 minutes, day and night, but no HRV.**
- **None of them hand over the scores their own apps show** — readiness, sleep score, Body Battery and the like.

## How I looked

- Period: December 1–20. I pulled the records stored in my phone's Health Connect, **split by source app (package name)**.
- I started wearing the Garmin on December 9, so Garmin covers 12 days and 10 nights.
- The Apple Watch doesn't write to Health Connect, so it's left out here. It serves as the reference point in the [next post](/nightletter-app/blog/en/same-night-different-sleep/).
- "Official list" means the Health Connect export list in each company's help pages. Sources are at the end.

## At a glance

| | Fitbit | Oura | Garmin |
|---|---|---|---|
| Heart-rate interval | Every 3 seconds | Every 5 minutes | Every 2 minutes |
| When heart rate exists | Day and night (78% of hours) | Almost only during sleep (34%) | Day and night (77%) |
| Heart-rate values per hour asleep | About 1,430 | About 10 | 30 |
| HRV | One number per night | Every 5 minutes overnight (about 84 a night) | None |
| Sleep stages | Awake/light/deep/REM, 1-minute boundaries | Awake/light/deep/REM, grouped into 5-minute blocks | Awake/light/deep/REM, 1-minute boundaries |
| Skin temperature | One per night (baseline plus that night's difference) | None | None |
| Steps, distance, calories | Per minute | One daily total | Steps per minute; distance and calories as daily totals |
| Workouts | 11, with activity names | 2 (short walks) | 1, with speed and elevation |
| Blood oxygen, breathing rate, resting heart rate | None | None | None |

## Heart rate: how dense?

**Fitbit** writes heart rate nearly every 3 seconds — over 410,000 values in 20 days, more than 1,400 for every hour asleep. It keeps coming during the day too, with values in 78% of the day's hours. That's enough to see when heart rate starts to fall after you drop off, and even the spike when you wake briefly at night.

**Garmin** writes once every 2 minutes. That's about a fortieth of Fitbit, but it arrives evenly day and night — plenty for the shape of the day or the overnight dip.

**Oura** writes once every 5 minutes, and 1,677 of its 1,789 values fall during sleep. Daytime heart rate barely comes through. Whatever the ring measures during the day, for an app reading Health Connect, Oura heart rate is "night heart rate".

## HRV: who gives the night's story?

**Oura** wins easily. HRV (RMSSD) arrives every 5 minutes through the night — more than 80 values per night — so you can see exactly when it rose and fell.

**Fitbit** gives one number per night. You can tell whether that night's HRV was higher or lower than usual, but not how it moved within the night.

**Garmin** wrote no HRV to Health Connect. The Garmin app shows HRV status inside the app, but other apps have no way to read it.

## Sleep stages: how fine-grained?

All three give four stages: awake, light, deep, and REM. The difference is the unit.

- **Fitbit and Garmin** write stage boundaries at 1-minute resolution, so even a one-minute waking is recorded.
- **Oura** groups stages into 5-minute blocks (97% of its stage pieces are multiples of 5 minutes). Wakings shorter than that may not show up in Health Connect.

## Skin temperature: Fitbit only

Only Fitbit wrote skin temperature: one baseline and one difference for that night. It's a per-night summary, not a curve through the night.

The Oura Ring is known for tracking temperature changes, but temperature isn't on its official Health Connect export list, and none showed up in the records.

## Activity and workouts

- **Fitbit** writes steps, distance, and calories per minute. Eleven workouts came through, labeled with names like "walking".
- **Garmin** writes steps per minute but distance and calories as one daily total. Its workout record comes with speed and elevation.
- **Oura** writes steps and active calories as a single daily total, so you can't tell when in the day you moved.

Over these 20 days, no device handed over a workout route (map).

## In the app, but not in Health Connect

Much of what each company's app shows never reaches Health Connect. I checked each company's official export list against what actually arrived.

**Oura** — the official list covers only activity (active calories, distance, exercise, steps), height and weight, sleep, heart rate, and HRV.

- Readiness score, sleep score — not on the list
- Temperature changes — not on the list, and none in the records
- Breathing rate, blood oxygen — not on the list, and none in the records
- Also, rings from Gen3 onward need an active membership for the Health Connect integration.

**Fitbit (Google Health app)** — writes the most types: heart rate, HRV, skin temperature, sleep stages, exercise, steps, and more.

- Sleep score, readiness, stress score — not on the list
- Blood oxygen — stated as read-only (it reads from Health Connect but doesn't write)
- Breathing rate and resting heart rate are listed as written, but none arrived in these 20 days.

**Garmin (Garmin Connect)** — Garmin's own help page was blocked when I tried to open it, so I relied on an article that cites it.

- Body Battery, HRV status, training load and training effect, intensity minutes, endurance score — reported as not shared
- Sleep score, stress, blood oxygen, breathing rate — not confirmed on the shared list, and none in the records

In short, **all three keep their own scores inside their own apps.** What reaches Health Connect is raw material — heart rate, HRV, sleep stages, steps — and the devices differ in how dense that material is.

## So what should you look at?

- **If you want to use the data in other apps, check what actually gets written.** What your device's app shows and what lands in Health Connect are different things.
- **To see the night's shape (the heart-rate dip, brief wakings),** a device with dense heart rate helps. Here, that was Fitbit.
- **For overnight HRV trends,** Oura was the only option.
- **To see daytime activity hour by hour,** you need per-minute data. Oura gives only a daily total.
- **Scores don't travel.** Move to another app and you leave the company's scores behind.
- **If you wear several devices, pick one source.** Unless you split the data by source, it will mislead you.

That's why Nightletter, the app I make, reads Health Connect records per source. (Full disclosure: I'm its developer.)

How differently the devices read the same night — total sleep, deep sleep, and the stage at the same moment — is in the [next post](/nightletter-app/blog/en/same-night-different-sleep/).

## Wrapping up

For an app reading sleep through Health Connect: Fitbit if you want breadth — heart rate, skin temperature, activity; Oura if you want the overnight HRV story; Garmin gives steady heart rate and sleep but leaves HRV empty.

This is one person over 20 days, and things may change with app versions or settings. What is your device handing to Health Connect?

## Sources

- Oura: [Health Connect by Android Integration](https://support.ouraring.com/hc/en-us/articles/10786105824531) (updated August 19, 2026)
- Fitbit (Google Health app): [How do I use Health Connect with the Google Health app?](https://support.google.com/fitbit/answer/14506680?hl=en)
- Garmin: [Here's everything Garmin will and won't share with Google Health Connect](https://www.androidcentral.com/wearables/garmin/heres-everything-garmin-will-and-wont-share-with-google-health-connect) (Android Central, June 30, 2025 — an article citing Garmin's help page)

---

*This post is a comparison based on personal records and each company's public documents, not medical advice. If you're worried about your sleep health, talk to a professional.*

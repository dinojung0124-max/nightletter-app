---
layout: post
title: "Reading sleep through Health Connect: each device gives you different data"
date: 2026-12-21
lang: en
alt_url: /blog/ko/health-connect-wearables/
description: "Twenty nights wearing an Oura Ring, Fitbit, Garmin, and Apple Watch at once. Total sleep differed by up to 64 minutes, and what each device writes to Health Connect differed just as much."
permalink: /blog/en/health-connect-wearables/
---

These days I sleep wearing several devices at once: an Oura Ring, a Fitbit, a Garmin, and an Apple Watch.

Building a sleep app made me more curious about how records land in Health Connect than about the measurements themselves. An app can only read what Health Connect was given.

I compared December 1–20, split by source package name. The short version:

**Raw measurements converge; the translation into sleep diverges. And how much each device writes to Health Connect varies a lot.**

## Same night, different sleep

The Apple Watch reported 49–64 minutes less sleep than Oura, Fitbit, and Garmin on the same nights. Those three stayed within 12 minutes of each other.

Deep sleep was Oura 85, Garmin 82, Fitbit 64, Apple Watch 43 minutes — a twofold spread. Awakenings were 12.6 per night on Apple Watch versus 2.1 on Fitbit.

The sensors aren't wrong; the algorithms translating signal into sleep differ. Heart rate sat at 59–62 bpm across devices, correlating at 0.95–0.99.

Heart rate has its own habits, though. Paired night by night, Fitbit read highest — on average 3.5 bpm above Oura and 4.5 bpm above Garmin, while Oura and Garmin stayed within 1–2 bpm of each other. A correlation above 0.95 means the ups and downs move together, not that the absolute values match. Fitbit gets the shape right with its dial sitting a few bpm high. So heart rate, too, is better read within one device — higher or lower than your usual — than compared across devices.

![Mean same-night difference versus Apple Watch](/nightletter-app/assets/img/chart-divergence.svg)

![Sleep stage composition by device](/nightletter-app/assets/img/chart-composition.svg)

Sleep onset and wake times also spread by 23–35 minutes on average, and who calls onset first has a clear pattern.

Oura called sleep onset earliest. On 13 of 19 nights it was first to say I'd fallen asleep; Fitbit took the rest, and Garmin and Apple Watch were never first. Paired night by night, Oura's onset averaged 17 minutes earlier than Apple Watch and 23 minutes earlier than Garmin, and Fitbit averaged 15 minutes earlier than Apple Watch. Oura and Fitbit sat within 3 minutes of each other.

Wake time spreads the other way: Oura was last to wake on 14 of 19 nights. Earliest onset, latest wake — Oura draws the widest sleep window. Structurally, Oura and Fitbit open their sessions with an awake stage while Apple Watch and Garmin start directly in a sleep stage, which seems to stretch both ends of the window.

The sleep midpoint, though — halfway between onset and wake — stayed within 16 minutes across devices. The ends spread but the middle holds, so for timing the midpoint is the sturdiest metric.

![Who calls sleep onset first — same-night comparison](/nightletter-app/assets/img/chart-onset-en.svg)

Each dot is one night; the thick bar is the mean. Oura calls onset 9 minutes before the nightly mean and Fitbit 4 minutes before, while Garmin and Apple Watch call it 8–9 minutes after. Wake time flips: Oura wakes 11 minutes after the mean, Apple Watch 15 minutes before.

![Sleep onset and wake times](/nightletter-app/assets/img/chart-timing.svg)

HRV was the surprise. RMSSD averaged Oura 44.5, Apple Watch 42.3, Fitbit 41.4 ms, correlating around 0.99. Raw signals like heart rate and HRV move together even when the sleep staging doesn't.

The dials still differ, though. Fitbit reads heart rate highest (+3.5 bpm vs Oura on paired nights), and Oura reads HRV a little high — its RMSSD averaged 2.1 ms above Fitbit's on the same nights. Apple Watch HRV is SDNN, so it shouldn't be compared directly with RMSSD; same name, different math, different number.

Splitting by sleep stage shows whether each device's staging carries the expected physiology. I grouped heart rate by each device's own stage calls.

![Heart rate and HRV by stage](/nightletter-app/assets/img/chart-stage-vitals-en.svg)

All four devices show the lowest heart rate in deep sleep (58–60 bpm), rising through light sleep to REM. REM heart rate sitting 3–4 bpm above deep is common to all. The staging disagrees across devices, but "deep is slow, REM is faster" holds inside each device's own calls.

Fitbit's higher heart rate shows up mostly in light, REM, and awake; in deep sleep it nearly matches Oura (59.5 vs 59.3 bpm). Garmin read lowest at every stage. Apple Watch sat near Oura (deep 59.0, REM 61.7 bpm), except its awake heart rate (60.6 bpm) came out lower than the others — it counts awakenings most often, so light arousals likely pull its awake average down.

Apple Watch HRV (SDNN) by stage ran deep 46.5, light 48.7, REM 44.3 ms — the REM dip matches Oura's direction — but awake was highest at 57.9 ms. SDNN grows with the measurement window, so longer awake stretches can inflate it. One more reason not to mix it with RMSSD.

![HRV by stage — RMSSD vs SDNN](/nightletter-app/assets/img/chart-hrv-stage-en.svg)

Only Oura lets you see HRV by stage — Fitbit gives one nightly summary and Garmin writes no HRV to Health Connect. Oura's RMSSD ran deep 49.8, light 46.7, awake 43.5, REM 34.9 ms: parasympathetic dominance in deep sleep, sympathetic tilt in REM. Textbook physiology, visible in a ring's data.

![Sleep heart rate and HRV](/nightletter-app/assets/img/chart-vitals.svg)

## Which device is best through Health Connect?

Fitbit gives the most. Over 410,000 heart-rate samples in 20 days, nearly one per second. It was also the only one writing skin temperature, and it logged the most exercise sessions (11). HRV, though, comes as a single nightly summary.

Oura is strong on HRV: 1,677 RMSSD samples, so you can see how it moved through the night. Sleep stages are dense too. But heart rate is only 1,789 samples — a two-hundredth of Fitbit's.

Garmin sits in the middle: 6,342 heart-rate samples and reasonable sleep stages. But it writes no HRV to Health Connect at all. You can see HRV status in Garmin's own app; no other app can read it.

The Apple Watch doesn't touch Health Connect. Nothing crosses to Android, so comparing it means exporting Apple Health data separately. Its staging is the most conservative about wakefulness, which is why its sleep totals run short.

Simultaneous-wear data lies to you unless you split it by source. That's why Nightletter, the app I make, reads Health Connect records per source. (Full disclosure: I'm its developer.)

## Wrapping up

For an app reading sleep through Health Connect: Fitbit if you want breadth — heart rate, skin temperature, exercise; Oura if you want HRV trends; Garmin covers sleep and heart rate but leaves HRV empty.

This is one person over 20 days, of course. It can't say which device is right — there's no polysomnography ground truth here. But the translations differ, and so does the data each device hands over.

What do you measure your sleep with? If you've worn two at once, I'd love to hear how far apart they were.

---

*This post is a personal comparison, not medical advice. If you're worried about your sleep health, talk to a professional.*

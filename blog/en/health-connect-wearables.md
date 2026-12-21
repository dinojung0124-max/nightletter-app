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

**The short version first.**

- **Raw measurements converge.** Heart rate and HRV moved together across devices (correlation 0.95–0.99).
- **The translation into sleep diverges.** On the same night, total sleep differed by up to 64 minutes, and deep sleep by a factor of two. For any given 30 seconds, two devices named the same stage only about seven times in ten.
- **What each device writes to Health Connect varies a lot.** One sends heart rate nearly every second; another sends no HRV at all.

## How I compared

- Period: December 1–20. I left out the one day with missing records and paired the remaining **19 nights** night by night.
- For Oura, Fitbit, and Garmin, I pulled the records from Health Connect **split by source app (package name)**.
- The Apple Watch doesn't write to Health Connect. I exported its Apple Health data separately and used it **only as a reference point**.

## What reaches Health Connect

| | Fitbit | Oura | Garmin | Apple Watch |
|---|---|---|---|---|
| Heart-rate samples (20 days) | Over 410,000 (nearly one per second) | 1,789 | 6,342 | Not in Health Connect |
| HRV | One nightly summary | 1,677 RMSSD samples (through the night) | None written | Not in Health Connect |
| Sleep stages | Yes | Dense | Reasonable | Not in Health Connect |
| Skin temperature | Fitbit only | No | No | Not in Health Connect |
| Exercise sessions | 11 (the most) | Fewer | Fewer | Not in Health Connect |

**Fitbit** gives the most. Heart rate arrives nearly every second, and it was the only one writing skin temperature. HRV, though, comes as a single nightly summary.

**Oura** is strong on HRV. RMSSD arrives through the night, so you can see how it moved. But its heart-rate samples are about a two-hundredth of Fitbit's.

**Garmin** sits in the middle. Heart rate and sleep stages come through fine, but it writes no HRV to Health Connect at all. You can see HRV status in Garmin's own app; no other app can read it.

## What the devices agreed on: raw signals

### Heart rate

Heart rate sat at 59–62 bpm across devices, correlating at 0.95–0.99.

Each device has its own habits, though. Paired night by night, Fitbit read highest — on average 3.5 bpm above Oura and 4.5 bpm above Garmin, while Oura and Garmin stayed within 1–2 bpm of each other. A high correlation means the ups and downs move together, not that the absolute values match. Fitbit gets the shape right with its dial sitting a few bpm high.

### HRV

HRV was the surprise. RMSSD averaged Oura 44.5, Apple Watch 42.3, Fitbit 41.4 ms, correlating around 0.99.

The dials still differ. On the same nights, Oura's RMSSD averaged 2.1 ms above Fitbit's. And Apple Watch HRV is SDNN, so it shouldn't be compared directly with RMSSD — same name, different math, different number.

![Sleep heart rate and HRV](/nightletter-app/assets/img/chart-vitals.svg)

### Heart rate and HRV by sleep stage

I grouped heart rate by each device's own stage calls. The staging differs across devices, but this shows whether each device's staging still carries the expected physiology.

![Heart rate and HRV by stage](/nightletter-app/assets/img/chart-stage-vitals-en.svg)

All four devices show the lowest heart rate in deep sleep (58–60 bpm), rising through light sleep to REM. REM heart rate sitting 3–4 bpm above deep is common to all.

Fitbit's higher heart rate shows up mostly in light, REM, and awake; in deep sleep it nearly matches Oura (59.5 vs 59.3 bpm). Garmin read lowest at every stage. Apple Watch sat near Oura (deep 59.0, REM 61.7 bpm), except its awake heart rate (60.6 bpm) came out lower than the others — it counts awakenings most often, so light arousals likely pull its awake average down.

![HRV by stage — RMSSD vs SDNN](/nightletter-app/assets/img/chart-hrv-stage-en.svg)

Only Oura lets you see HRV by stage. Its RMSSD ran deep 49.8, light 46.7, awake 43.5, REM 34.9 ms: parasympathetic dominance in deep sleep, a sympathetic tilt in REM. Textbook physiology, visible in a ring's data.

Apple Watch HRV (SDNN) by stage ran deep 46.5, light 48.7, REM 44.3 ms — the REM dip matches Oura's direction — but awake was highest at 57.9 ms. SDNN grows with the measurement window, so longer awake stretches can inflate it. One more reason not to mix it with RMSSD.

### Sleep midpoint

Onset and wake times spread across devices (below), but the sleep midpoint — halfway between them — stayed within 16 minutes across devices. The ends spread but the middle holds, so for timing the midpoint is the sturdiest metric.

## Where the devices disagreed: the translation into sleep

### Total sleep

The Apple Watch reported 49–64 minutes less sleep than Oura, Fitbit, and Garmin on the same nights. Those three stayed within 12 minutes of each other.

![Mean same-night difference versus Apple Watch](/nightletter-app/assets/img/chart-divergence.svg)

### Deep sleep and awakenings

| | Oura | Garmin | Fitbit | Apple Watch |
|---|---|---|---|---|
| Deep sleep | 85 min | 82 min | 64 min | 43 min |

Deep sleep spread by a factor of two, and awakenings ran 12.6 per night on Apple Watch versus 2.1 on Fitbit.

![Sleep stage composition by device](/nightletter-app/assets/img/chart-composition.svg)

### Did they call the same moment the same stage?

Comparing totals can hide something. Two devices may report similar deep sleep overall yet place it at different times. So I cut each night into 30-second slices and counted how often two devices gave the same stage (awake, light, deep, REM) for the same slice. Only time that both devices recorded is compared.

| Pair | Same stage for the same 30 seconds |
|---|---|
| Oura – Fitbit | 75% |
| Fitbit – Apple Watch | 73% |
| Oura – Apple Watch | 70% |
| Oura – Garmin | 67% |
| Fitbit – Garmin | 62% |
| Garmin – Apple Watch | 59% |

Seven in ten sounds decent, but more than half of each night is light sleep, so a good share of matches happen by chance — both simply saying "light". Taking that chance share out, agreement is mostly moderate, and pairs with Garmin came out lowest. Garmin only had stage data for 10 nights, though, so its sample is small.

By stage, the difference was clear.

- **Deep sleep and REM agreed fairly well.** Deep-sleep totals differed by up to a factor of two, but the stretches each device called deep mostly overlapped.
- **Awake and light sleep agreed poorly.** A brief waking is "awake" to one device and "light sleep" to another — the same story as the awakening counts above (Apple Watch 12.6, Fitbit 2.1).

One note: Oura writes its stages to Health Connect in 5-minute blocks, which puts it at a slight disadvantage in a 30-second comparison.

### Onset and wake times

Onset and wake times also spread by 23–35 minutes on average, and who calls onset first has a clear pattern.

Oura called sleep onset earliest. On 13 of 19 nights it was first to say I'd fallen asleep; Fitbit took the rest, and Garmin and Apple Watch were never first. Paired night by night, Oura's onset averaged 17 minutes earlier than Apple Watch and 23 minutes earlier than Garmin, and Fitbit averaged 15 minutes earlier than Apple Watch. Oura and Fitbit sat within 3 minutes of each other.

![Who calls sleep onset first — same-night comparison](/nightletter-app/assets/img/chart-onset-en.svg)

Each dot is one night; the thick bar is the mean. Oura calls onset 9 minutes before the nightly mean and Fitbit 4 minutes before, while Garmin and Apple Watch call it 8–9 minutes after. Wake time flips: Oura wakes 11 minutes after the mean, Apple Watch 15 minutes before.

Wake time spreads the other way: Oura was last to wake on 14 of 19 nights. Earliest onset, latest wake — Oura draws the widest sleep window. Oura and Fitbit open their sessions with an awake stage while Apple Watch and Garmin start directly in a sleep stage, which seems to stretch both ends of the window.

![Sleep onset and wake times](/nightletter-app/assets/img/chart-timing.svg)

### Why they split

The sensors aren't wrong; the algorithms translating signal into sleep differ. Given the same heart rate and movement, each device decides differently where sleep begins and how brief a stir still counts as waking.

## So what should you look at?

- **Don't compare across devices.** Total and deep sleep are translated differently by each one. Watch whether they rise or fall against your usual on the same device.
- **Read heart rate within one device too.** The shape matches, but the dial sits a few bpm apart.
- **Use the midpoint for sleep timing.** It moves far less than onset or wake time.
- **Compare HRV only within the same math.** RMSSD and SDNN are different numbers.
- **If you wear several devices, pick one source.** Unless you split the data by source, it will mislead you.

That's why Nightletter, the app I make, reads Health Connect records per source. (Full disclosure: I'm its developer.)

## Wrapping up

For an app reading sleep through Health Connect: Fitbit if you want breadth — heart rate, skin temperature, exercise; Oura if you want HRV trends; Garmin covers sleep and heart rate but leaves HRV empty.

This is one person over 20 days, of course. It can't say which device is right — there's no polysomnography ground truth here. But the translations differ, and so does the data each device hands over.

What do you measure your sleep with? If you've worn two at once, I'd love to hear how far apart they were.

---

*This post is a personal comparison, not medical advice. If you're worried about your sleep health, talk to a professional.*

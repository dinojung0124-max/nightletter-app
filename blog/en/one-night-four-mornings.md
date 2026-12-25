---
layout: post
title: "One Night, Four Mornings: How Oura, Fitbit, Garmin — and Nightletter — Talk About Your Sleep"
date: 2026-12-14
lang: en
alt_url: /blog/ko/one-night-four-mornings/
description: "I slept wearing an Oura Ring, a Fitbit and a Garmin for a week. Same nights, very different mornings — and why Nightletter leads with a story and turns that story into its score."
permalink: /blog/en/one-night-four-mornings/
---

![One night, four mornings](/nightletter-app/assets/img/hero.svg)

For the past week I slept wearing three devices at once: an Oura Ring, a Fitbit, and a Garmin watch, all syncing into Health Connect. Same nights, three different sets of numbers.

Bedtime and wake time agreed within about 15 minutes. Almost everything else diverged. "Awake time" averaged 22 minutes according to Fitbit and 52 minutes according to Oura. Total sleep for the same night differed by 30 to 60 minutes depending on which device I believed. So the interesting question became less "which device is right?" and more "how does each app talk about the night in the morning?" Here is that comparison, including Nightletter, the sleep app I build. (Full disclosure: I'm its developer.)

![Awake time by device](/nightletter-app/assets/img/awake-time.svg)

![Total sleep by device](/nightletter-app/assets/img/total-sleep.svg)

## Oura: a coach's voice, organized around a score

Oura's morning starts with the Readiness Score: one number, 0–100, answering "how ready are you today?" Below it, contributors are grouped into Recovery, Sleep, and Body Balance, comparing HRV, resting heart rate, temperature and respiratory rate against your usual. The tone is a calm coach. It surfaces pattern insights and offers an Advisor that can build a seven-day plan.

The information depth is the best of the four. But it is organized around the score, so the morning mood easily hangs on a single number. The difference between 84 and 86 rarely means anything, yet the crown icon at 85 sets the tone of the day.

## Fitbit: an optimistic friend, a light summary

Fitbit (now the Google Health app) also gives a 0–100 sleep score, but the mood is different. In my data Fitbit reported the least awake time and the most total sleep. The score leans heavily on duration, and the bands are generous, so mornings feel mostly positive.

The tone is light and encouraging; deeper metrics live in a separate tab. It is the easiest to check every morning, but it rarely says what to change today. The information is there; the story is missing.

## Garmin: a training coach, the densest dashboard

Garmin stacks sleep score, Body Battery, HRV status, stress and training readiness into one view. Sleep is not an end in itself; it feeds "how hard can you train today?" Sleep Coach even prescribes tonight's needed sleep in ten-minute increments.

The tone is analytical and directive. For athletes that density is a feature; for someone who only wants sleep, mornings feel like reading a dashboard. In my week Garmin started sleep latest, ended it earliest, and gave the least REM. Conservative measurement plus a firm tone makes nights feel worse than they were.

## Nightletter: the story first, the score from the story

What Nightletter hands you first in the morning is not a score but a short story about the night: first the state of the night — a well-slept night, a fragmented night, a short night, an early waking — then two or three numbers compared with your usual, and finally one thing to try today.

For example, last night in Oura's numbers:

> Last night was longer and deeper than usual. You slept 8 hours 10 minutes with a generous 1 hour 50 minutes of deep sleep, though you were awake for 58 minutes during the night. Try keeping the 11 p.m. bedtime rhythm tonight.

Nightletter does have scores — two of them. The **sleep habit score** looks at how long you slept, how far your bedtime and wake time drifted from your usual, naps, and phone use. The **recovery score** looks at how much HRV and sleeping heart rate worsened against your usual, and how unbroken the night was (it only appears with devices that hand over HRV). The point is that neither is a separate calculation. Each one counts up the same judgments that wrote the story — **the message, turned into a score**. If the story says "you fell asleep later than usual," that line is also what the score takes points off for, and under the score every deduction is listed with its reason. So the number and the words never disagree. There are no "good" or "poor" labels, and because the recovery score only subtracts for signals that got worse, 100 doesn't mean a perfect night — it means nothing got worse than your usual. The scores live in the history and trend views for watching the trend; the first thing you see in the morning is still the story.

The design principles: never assert a cause ("stress made you sleep badly" becomes "may have carried into the night"); never praise a night that contains a warning signal, because false reassurance is the real risk; and write the morning letter on-device with a deterministic rule engine — 75 rules judge the night and fill sentence templates with numbers, so the same input always produces the same letter. No LLM inventing text each morning. The only way your records leave the phone is the optional AI doctor: when you add your own Gemini API key and send a question yourself, a summarized part goes to Google with it.

The weaknesses are clear too. With no hardware of its own, Nightletter depends on the quality of data arriving in Health Connect. And the scores are only as accurate as the story: a line with no data is simply left out, and a night with no data gets no score.

## What user blogs actually say

Reading Korean and international user blogs, three patterns repeat:

1. **Scores build the habit.** Korean Oura reviews all say the same thing: checking the sleep score became the first act of the morning. A six-month English-language review shows the upside — one glass of wine cutting deep sleep 40–50%, screens off after 9 p.m. lifting deep sleep from 35 to 55 minutes.
2. **Interpretation is left to the user.** Why this score, and what to change, gets filled in by self-experiments and community tips. A Fitbit essay about scoring 61 on sleep — "now I can be graded on sleeping" — captures the confusion when tips stay generic.
3. **Over time, the score starts grading the person.** One blogger wore Oura for four years, then put it in a drawer after arguing with a readiness score of 61 on a day that felt like 80: the data had moved from informing to evaluating. A new parent titled their post "Garmin is a Bully" after weeks of sleep scores in the 40s and training readiness of 1. An eleven-week audit of Garmin readiness concluded it is a good sleep-debt detector but a poor training-stress gauge, and called Body Battery "the most intuitive number, and the one I trust least."

## What the validation studies say

All three devices are good at sleep-versus-wake and weaker at stages. Oura reached 76.3% four-stage agreement in a 2024 Brigham and Women's Hospital validation, the best among consumer devices, with wake specificity around 73–75%. A Fitbit meta-analysis found sleep sensitivity of 0.95–0.96 but specificity of 0.58–0.69 — strong at calling sleep "sleep", weaker at calling wake "wake", which matches my week. Garmin's REM detection was the weakest in a 2025 six-device comparison, again matching my data.

Researchers have a name for score obsession that worsens sleep: orthosomnia. In a 2018 experiment, people told (falsely) that they had slept badly felt sleepier and more fatigued all day, with no objective performance difference. The number shaped the day more than the night had.

That is why Nightletter doesn't lead with a score. Packaging a measurement with 30-minute error bars as a precise 0–100 verdict lets the packaging run your morning. So the morning opens with a sentence — "last night was like this, compared with your usual it looks like this, try this one thing today" — which keeps the error as error and hands over only the action. The score is just the tally of the judgments behind that sentence, and it always comes with its reasons, so no single number stands alone as a verdict.

Scores are not bad in themselves: they are easy to share, easy to compare, and they build habits. The problem is when the score becomes the only language. In Nightletter the score summarizes the story; it doesn't replace it. A story still has to work harder to earn the morning habit — which is why the scores are there, built from the same judgments as the story, alongside a check on whether you followed yesterday's guide.

## References

- Oura Readiness Score: https://ouraring.com/blog/readiness-score/
- Oura sleep validation summary: https://ouraring.com/blog/how-oura-measures-sleep-and-validates-accuracy/
- Oura Gen3 validation (Sleep Medicine, 2024): https://pubmed.ncbi.nlm.nih.gov/38382312/
- Fitbit accuracy meta-analysis: https://www.researchgate.net/publication/336623354_Accuracy_of_Wristband_Fitbit_Models_in_Assessing_Sleep_Systematic_Review_and_Meta-Analysis
- Garmin sleep features: https://www.garmin.com/en-NZ/blog/11-reasons-to-wear-your-garmin-watch-to-sleep/
- Orthosomnia overview: https://en.wikipedia.org/wiki/Orthosomnia
- Why I Stopped Tracking My Sleep: https://thesunrisedigest.com/rest/why-i-stopped-tracking-my-sleep/
- Garmin is a Bully: https://scottiehill.substack.com/p/garmin-is-a-bully

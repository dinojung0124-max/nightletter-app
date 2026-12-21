Title options
1. A sleep app's morning letter — won't it just say the same thing every day?
2. Writing morning letters with 76 rules — how varied are Nightletter's messages?
3. The hard part of writing a letter instead of a score

Body (ready to paste)

When I set out to build a sleep app that writes a morning letter instead of a sleep score, my first worry was this:
what if it keeps saying the same thing every day?

"Last night was a bit shorter than usual. Take it easy today."
If a line like that shows up three days running, nobody reads it anymore.
A score is a number, so repeating is fine. Words that repeat get noticed right away.

So I counted how varied Nightletter's messages actually are.


How the letter is made

An LLM doesn't write it.
76 rules compare the night's record with that person's own usual,
and the night gets one of 11 states:
possibly unwell, evening load, stress, low recovery, slow to fall asleep, broken sleep, early waking, short sleep, timing shift, a good night, a quiet night.

Because the baseline is "your usual", the same sleep duration can be two different states:
a night shorter than usual, and an ordinary night for someone who always sleeps short.

There are five texts on screen:
last night's story, recent trend, today's workout guide, workout trend, and a note on the workout you just did.
Each rule carries its own advice variants — 198 of them in total.


The same state doesn't open the same way

Even a quiet night has three openings:
"Last night was about your usual."
"Last night went much like usual."
"Last night wasn't very different from usual."
They rotate by date, and the app never picks yesterday's line again today.

A good night opens with praise: "Last night, you slept well."
If it really was a good night with nothing else going on, there's no to-do at all —
it ends with a single line like "Falling asleep and staying asleep both went smoothly."
Handing out homework on a good night is nagging too.

On a short night, it gives the reason first and then a suggestion:
"When short nights keep adding up, daytime sleepiness tends to build. Tonight, it's best to go to bed a little earlier than usual."

I also counted from real records.
Taking 34 "today's readiness" notes from one user's 92 days of cards and stripping out the numbers, the sentences split into 20 patterns.


Messages for unusual days

After a night of drinking, the app can't know you drank.
What it can see is heart rate rising soon after you fall asleep while HRV drops sharply around then. So it says:
"Last night, just after you fell asleep, your heart rate rose and recovery (HRV) dropped sharply. A late drink or meal, exercise close to bedtime, or a tense day may have played a part."
It doesn't claim it was alcohol, because other things produce the same pattern.
The advice follows the same line: "it's best to finish drinks, meals and exercise at least 3 hours before bed."

On the first night of a trip abroad, it detects the time-zone shift.
If your time zone moved two hours or more since the night before, it says so on that first night only:
"Your time zone recently shifted by about ○ hours to the east (travel/jetlag)."
The light-exposure advice depends on whether you went east or west,
and for the first two or three days after arrival it suggests moving meals, activity, and sleep to local time.

Nights slept above 2,000 meters get their own reading too:
"The first couple of nights at altitude are typically light - many people settle over the following days, so there's no need to read this night as a habit problem."
The first-night effect of sleeping somewhere unfamiliar is handled the same way.


Rules about what not to say

What matters most for variety, I think, isn't the number of sentences but the rules about what not to say.

Even when recovery looks good enough to praise, if a single contradicting signal fires that night, the whole praise family stays silent.
Telling someone "you slept well" on a night short on deep sleep breaks trust on the spot.

There are no sentences that assert a cause either.
When the direction of a link can't be told, it only goes as far as "these may be connected."


Not reading like a machine

Letters written by a rule engine can easily feel mechanical.
So instead of stringing observation, cause, and advice together in order,
it settles the night's state first and then assembles one piece of writing.
When the same state continues, it varies the topic or the side observation,
and it tidies the surface — particles, how times are written — so it reads closer to how a person talks.

The optional "polish wording" feature uses an on-device model.
But a rewrite is used only if it keeps every number and safety line intact;
if it doesn't pass, you see the original wording.


A score never gets old, but it explains nothing.
Words explain, but they get old when they repeat.
Writing a letter worth reading every morning, somewhere in between, is what this app is trying to do.

Do you check a score in the morning, or read a few words?
I'd also like to know how it feels when the same advice shows up every day.

Tags
sleep, wearables, Nightletter, sleep app, Health Connect, rule engine

Notes (check before posting)
- Numbers follow the app repository as of 2026-12-21: 76 rules (title of `docs/룰_대장.md`), 198 advice variants (`rules.json`).
- Quoted sentences are the app's current English wording (`rules_en.json` and the story text).
- "92 days · 34 readiness notes · 20 patterns" could not be re-checked in the app repository. Confirm the source before posting.
- On the store version (Samsung Health data via Health Connect), HRV doesn't come through, so the alcohol-pattern signal never fires. Whether to mention this is up to you.
- Adding real screenshots of a few recent morning letters would help (only your own records).
- No real names included.

# Privacy policy (Nightletter)

Last updated: 2026-12-24 · Contact: dinojung0124@gmail.com

> This is an English translation. If it differs from the Korean original, the Korean original prevails.

## Summary: how this app works

**All analysis of your health data happens on your device.** Nightletter has no server.
Sleep and exercise messages are created by a rules engine on your device, and the results are stored only on your device.
Health data leaves your device in one case only: **the AI doctor, when you set it up and send a question yourself.**
The other outside services used by optional features are also listed in section 2 below.

## 1. Information we handle

| Information | Source | Where it is processed and stored |
|---|---|---|
| Health data such as sleep, heart rate, heart rate variability (HRV), respiratory rate, blood oxygen, skin temperature, steps, and exercise | Health Connect (when you grant permission) | Analyzed and stored **only on your device** (the one exception is the summarized part sent when you ask the AI doctor a question; see section 2) |
| Daily card text, grades, and notification history | Created by the app from the data above | On your device |
| Phone use records (optional, off by default) | Android's usage access (when you turn it on in phone settings) | Analyzed and stored **only on your device**; never sent out (not to the AI doctor either). See section 1-2 |
| Morning sleep feel, monthly check-ins, and "why I woke" marks (self-reports) | Entered by you (optional) | On your device |
| AI doctor conversation history | Your questions (optional feature) | On your device (last 200) |
| Location (optional, off by default) | Exercise routes from Health Connect; your device's last known location | Converted to place labels on your device. **Raw coordinates never appear in cards, notifications, logs, or export files.** The center points kept to tell places apart are rounded to about 110 m and stored only inside the app; turning the feature off deletes them |
| Profile (birth year, sex, height, weight, max heart rate (optional), sleep plan safety check items, and what wakes you at night (shift work, child care, patient care)) | Entered by you (optional) | On your device |
| Text shown in notifications and on the home-screen widget | Card text created by the app | On your device (notifications and the widget are shown by your device) |
| Update check record (the last time a check succeeded, and the fact that a new version exists) | The app | On your device |
| Consent record (version agreed, time, optional items) | First-run consent | On your device |

What we do not collect: accounts, contacts, advertising IDs, payment details. The app contains no advertising or analytics (tracking) SDKs.
The app does not receive your email address. If you send a support, error report, or diagnostic email yourself, the operator can see the sender address (section 2).

## 1-1. Information read from Health Connect

Nightletter **only reads** records stored in Android's **Health Connect**. It never writes or deletes records in Health Connect.
It reads only the items you allow on Health Connect's permission screen, and you can withdraw that permission at any time in Health Connect settings.
Several apps (watches, bands, workout apps, and so on) can save records to Health Connect. For each type of data, the app uses records from **one app you choose** (you can change this in Settings › Data sources).

The 18 Health Connect permissions below are the only ones the app requests. Sleep and heart rate are required; the rest are optional.

| Item | Required / optional | Purpose |
|---|---|---|
| Sleep records (sleep time, sleep stages) | Required | Sleep cards, recovery grade, sleep plans |
| Heart rate | Required | Recovery during sleep, exercise intensity zones |
| Heart rate variability (HRV) | Optional | Recovery during sleep |
| Blood oxygen | Optional | Reference signal during sleep |
| Respiratory rate | Optional | Reference signal during sleep |
| Skin temperature | Optional | Reference signal during sleep |
| Steps | Optional | Activity level and daily rhythm |
| Exercise records (type, duration) | Optional | Exercise cards |
| Exercise route (route location and altitude) | Optional | Place insights (if turned on) |
| Workout speed | Optional | Exercise intensity and efficiency analysis |
| Workout distance, total calories burned, elevation gained | Optional | Exercise cards, training load |
| VO2 max | Optional | Exercise cards |
| Height, weight | Optional | Reference comparisons (birth year and sex are entered in the app) |
| Read past records | Optional | The Android permission needed to read earlier history on first connection |
| Read in the background | Optional | The Android permission needed to check for new records while the app is closed |

- On first connection the app also reads past records (up to a 180-day analysis window), and it checks for new records about once an hour even when the app is closed (if you allow Health Connect's past-data and background-read permissions).
- The exercise route is read only if you turn on place insights and allow the route permission, and only when you open the app and sync.
- Records that are read are kept only as analysis files and cards on your device and are not sent to the operator (there is no server). Exceptions for optional features you turn on are described in section 2.
- Retention and deletion are as described in section 5. If you withdraw permission in Health Connect, the app stops reading new records from then on, and analysis results already stored on your device can be removed with "Delete all my data".
- Use of information received from Health Connect adheres to the [Android health permissions policy](https://support.google.com/googleplay/android-developer/answer/12991134), including the **Limited Use** requirements. It is used only for the purposes above (sleep and exercise analysis on this device), never for advertising, and is never sold or transferred. The AI doctor uses it only to answer a question you send.
- Security: records that are read and analysis results are kept in app-private storage on your device that only this app can access, and are excluded from Android cloud backup (section 3). The app never copies records to other folders automatically.

## 1-2. Phone use records (Phone use, optional)

The Phone use feature reads this phone's usage records through Android's **usage access** permission, to show when and how you used your phone during the day.
The app cannot turn this permission on itself. It reads the records only if you turn Nightletter on in phone settings › Usage access. If you don't, the Phone use tab and the phone use row on the Sleep tab don't appear.

- What we read: which app was on screen and when (including the app's name and category), when you unlocked the phone, when the screen turned on and off, and the periods when the phone was switched off. To tell apart time you used the phone while walking, the app also looks at the steps this phone counted in Health Connect.
- What we don't read: anything inside apps. No messages, searches, on-screen content, or taps.
- What it's used for: to show the Phone use tab (your week's usage pattern) and the phone use row on the Sleep tab, to count toward the sleep habit score, and to choose sentences in last night's story (for example, leaving out the question about whether you looked at your phone before bed). In the sleep habit score, use in the 30 minutes before you fall asleep, use that carries on after you fall asleep, and use during the night lower the score when it is high; on a night when none of these applies, the score can recover a little of what other deductions took off (up to 3 points). Measured sleep numbers such as sleep time, sleep stages, and heart rate don't change.
- Where it's kept: only in the app's private storage on your device. Detailed records are deleted after 14 days, and night and day summaries after 180 days. Category changes you make for apps also stay on this phone.
- Not shared: it is not sent to the operator, and it is not included in the AI doctor, export files, or Android cloud backup.
- To delete or turn off: you can delete the records any time in Settings › Phone use › Delete phone record. If you turn off the permission in phone settings, the app stops reading. "Delete all my data" also deletes these records.

## 2. When data leaves your device (only when you turn it on or send it yourself)

- **AI doctor (optional)**: If you enter your own Google Gemini API key in Settings and send a question, the following is sent together with the question to Google's Gemini API:
  - What the date card you were viewing showed: last night's story, today's to-do, overall grade and the evidence for each cell, safety notice, two-week goal, how well you followed guidance, today's workout guidance
  - The last 30 days: the periods when signals were on, weekly medians, and a night-by-night table of sleep measures (bed and wake times, time to fall asleep, sleep time, sleep efficiency, time awake, deep and REM share, heart rate during sleep, HRV, breathing irregularity)
  - Explanations built into the app (what each signal means, guidance, references)
  - A summary of your workout records (totals, types, weekly trend, intensity, training load, latest workout)
  - Your question as you wrote it, and your API key for authentication

  Original records (CSV), location coordinates, and your profile (birth year, sex, height, weight) are not sent. However, if a threshold that depends on your age is written into an explanation, that value goes along. If a place name appears in the card text, that name goes along, but coordinates do not.
  If you have not entered a key or do not send a question, nothing is sent. Answers are saved on your device (last 200).
  What is sent is handled under Google's Gemini API terms, and Google's retention and use terms differ depending on your key's plan (free or paid). On the free tier, Google may use what you send to improve its services and people may read it, and Google's terms ask you not to send sensitive personal information on the free tier. The operator does not receive or keep this content.
  Before your first question is sent, the app shows what is sent and the points above and asks for your consent. You can withdraw consent anytime in Doctor settings; after that, nothing is sent until you agree again.
  When the app checks the model list, only the key is sent to Google, with no health data.
- **AI polishing (optional, off by default)**: Polishing card text is done **only by an on-device model (Gemini Nano)**. Nothing leaves your device through this feature. The model download is handled by your device's system service (AICore); the app sends no health data.
- **Place insights (optional, off by default)**: When you turn this on, the app asks for location permission (approximate and precise, while the app is in use only). It does not request background location.
  It uses the exercise route from Health Connect, and your device's last known location read at most once per date during a sync where new sleep arrived, only to tell places apart. It does not track you continuously.
  When it first records a new place that is not where you usually are, it sends those coordinates, rounded to about 110 m, to Android's geocoder (which uses Google servers) to get a district or city name. Your home is not looked up and is shown only as "home", and street names and house numbers are not used.
- **Show weather in the sky (optional, off by default)**: When you turn this on, the sky at the top of the app shows rain while it's raining. To get the weather, the app sends only a latitude and longitude rounded to one decimal place (about 11 km), taken from your device's last known location (or one approximate location request if there is none), to the weather service of the Norwegian Meteorological Institute (MET Norway), at most once an hour. No health data is sent.
  The location is not stored; the app keeps only an hour-by-hour "rain / no rain" on your device. Turning this off deletes the saved weather. Weather data is provided by MET Norway under CC BY 4.0.
- **Error reports (optional)**: Only if you turned this on during first-run consent, when the app crashes it asks for confirmation on the next launch and then opens a draft in your mail app. It is delivered only if you send the email. It contains the error record (stack trace), app version, Android version, device model, brand, any comment you wrote, and start and crash times. No health data is included.
- **Diagnostic data (only when you send it)**: The app asks when fetching is slow or fails, and you can also open it from Settings. The content to be sent is shown on screen first, and it leaves only if you tap "Send by mail" or "Share".
  It contains app and device info, whether each permission is allowed, the list of health apps on this phone, record counts and times per type and app, which days have records, sync state, and a diagnostic log. Health values such as sleep or heart rate, and card text, are not included.
- **Contact us**: Opens an email draft that includes the app version. It is delivered only if you send it.
- **Export (when you tap it)**: Creates a ZIP file in a location you choose. It contains processed records, card text, profile, self-reports, AI doctor conversations, and the consent record (location coordinate files and API keys are excluded), and you can leave out the self-reports. You decide where to keep that file and whom to share it with.

All of these emails go to one address: dinojung0124@gmail.com.

## 2-1. App update checks and review requests (Google Play)

- An app installed from Google Play asks Google Play's in-app update feature whether a new version is available. No health data is used for this check. The app stores only the time of the last successful check and the fact that a new version exists, on your device.
- The app takes no payments and does not read your purchase history.
- The review request window is shown by Google Play. The app does not receive your review.

## 3. Device backup

- Android **cloud backup (Google Drive) does not include health data, cards, profile, or API keys.**
- On Android 12 and later, records move along only when you **transfer directly to a new device (device-to-device transfer)**, and API keys are not moved even then. On Android 11 and earlier, records are not transferred, so the app reads Health Connect again to rebuild cards.

## 4. Sharing with third parties and transfers abroad

The operator does not provide your health data to third parties.
However, if you use the features in section 2, the related information is sent to Google (Gemini API, geocoder, Google Play), and Google's servers may be located abroad. Google's terms and policies apply in that case.
If you turn on "Show weather in the sky", an approximate location (about 11 km) is sent to the Norwegian Meteorological Institute (MET Norway, Norway), and MET Norway's terms of use apply.

## 5. Retention and deletion

- Data is kept on your device until you delete it or uninstall the app.
- **Settings › Data & privacy › Delete all my data** immediately removes the data the app created (cards, records, profile, settings, keys, scheduled notifications). Exported files are in the location you chose, so the app does not delete them.
- This app does not read or write your calendar, and it does not ask for calendar permission.
- Original records stored in Health Connect belong to the apps that recorded them, so this app does not delete them. You can withdraw the app's access in Health Connect settings.
- Place data is deleted as soon as you turn place insights off in Settings.
- Phone use records are deleted after 14 days (details) and 180 days (summaries), and you can delete them right away in Settings › Phone use.
- Content sent to the AI doctor is processed by Google, so the operator cannot delete it. Please check your Google account as Google describes.

## 6. Children

This app is not intended for children under 14.

## 7. Notice about health information

Nightletter provides **wellness reference information**. It is not a medical device and is not intended to diagnose, treat, or
prevent any disease. For details, see the **Medical notice** in the app.

## 8. Changes

If this policy changes, we will announce it in this document and in the app, and ask for your consent again for important changes.

# ASD Behavioral Inference Analysis- a pilot project

Research prototype that applies the configuration evaluated in this project to new video clips. It identifies observable stimming actions with timestamps using Gemini, adds literature-based context from a knowledge base, shows how reliable each action was in held-out testing, and lets people review and give feedback on the results.

**Screening aid for review by a person. Not a diagnosis.** The app infers actions from observable movements only; it does not interpret emotions, needs or intentions.

---

## Live access

| | |
|---|---|
| **Live app** | Google AI Studio share link — *provided with the course submission* (`[https://ai.studio/apps/8f49c1ce-857c-4d11-9c99-963788db7bfa](https://ai.studio/apps/8f49c1ce-857c-4d11-9c99-963788db7bfa)`) |
| **Requires** | A Google account (the link opens the app in Google AI Studio) |
| **Source code** | This folder |
| **Experiment notebook** | [`../notebook/gemini_stimming_experiment_final.ipynb`] which follows `..\notebook\pilot_experiment.ipnyb`|

### Why the app is shared through Google AI Studio and not deployed to Google Cloud

Google AI Studio can publish apps to Google Cloud Run. Two routes exist:

1. **Starter Tier** (free, up to two apps, no billing account) — this option was **not offered for the project account** at the time of submission. Google decides eligibility, and it cannot be changed by support.
2. **Standard deployment** — requires a Google Cloud project **with a billing account**. Activating the Google Cloud free trial requires a payment method, and for the available payment method Google also required a **one-time prepayment**.

The project was carried out using **free resources only** (Gemini API free tier, no paid billing). The app is therefore shared through **Google AI Studio's share function**, which runs the same project, configuration and code without a Cloud deployment. Anyone with a Google Cloud billing account can deploy this code unchanged with AI Studio's **Publish** button or on any Node.js host (see *Run locally*).

---

## What the app does

| Feature | Description |
|---|---|
| **Input** | Upload a video (≤ 60 s, ≤ 20 MB), enter a public YouTube link with start/end times, or analyse up to 50 YouTube clips from an Excel/CSV file (batch) |
| **Analysis** | One Gemini request per clip, built exactly as in the evaluated few-shot condition: 8 labelled example clips from the training split + the clip + the structured prompt |
| **Four-level report** | **L1** action, timestamps, observed movement, confidence · **L2** behavioural category · **L3** possible communicative meaning (from literature, not inferred from the clip) · **L4** support considerations (for discussion, not a diagnosis) |
| **Reliability** | Badge per detected action from the held-out test set (F1, number of test clips, run range) |
| **Explainability** | "Why this result?": the visible evidence, the example clip Gemini was shown, test reliability, and what the action was most often confused with in testing |
| **Reviewer feedback** | Optional per event (Agree / Partly / Disagree / Not sure, corrected label and times) and per clip (missed actions); summarised next to the automatic test results |
| **Exports** | CSV, Excel (batch: Events, Clips, Settings, Instructions sheets), one-page HTML/PDF report |
| **Pages** | Analyse · Reviews · Knowledge Base · How this was tested · Guide · About & Method |

---

## Configuration (single source of truth)

All analysis settings are read from two files; nothing is hard-coded elsewhere.

| File | Contents |
|---|---|
| `src/data/app_config.json` | Model `gemini-3.5-flash-lite`, temperature 0, 2 fps, medium resolution; system instruction; structured prompt; JSON schema; 8 few-shot example clips with answers and wording; knowledge base (12 labels, Levels 2–4, references); per-action test reliability; max clip length 60 s |
| `src/data/explainability.json` | Test-set summaries used for explanations (confusions, timing, consistency, overall results, limitations) |

**Prompt fingerprint `07409c838e`** — identical to the configuration evaluated on the held-out test set (79 videos, 3 runs). Feedback and explanations are display-only: they never change the model's output or configuration.

Held-out test result (F1 at temporal IoU ≥ 0.5): few-shot **0.266**, structured 0.175, general 0.166; few-shot was reliably better than both (paired bootstrap, 95% CI). See the notebook for full results and limitations.

---

## Structure

```
server.ts                  Express server: builds the Gemini request, calls the API (key stays on the server),
                           converts YouTube times, handles errors and timeouts
server/knowledgeBase.ts    Knowledge-base lookup
src/App.tsx                Main application (Analyse page, upload / YouTube / batch flows)
src/components/            Pages and panels (report levels, timeline, feedback, reviews, how tested, guide, about)
src/utils/                 Config and explainability loaders, YouTube helpers, Excel batch import/export, exports, feedback analytics
src/firebase.ts            Firebase Authentication and Firestore access
src/data/                  app_config.json, explainability.json
firestore.rules            Firestore security rules (users access only their own data; admin allowlist for feedback summaries)
.env.example               Required environment variables
```

**Stack:** Express, React 19, TypeScript, Vite, Tailwind CSS, `@google/genai`, Firebase Authentication and Firestore, `exceljs`.

---

## Run locally

Requirements: Node.js 22 or later, a Gemini API key, and (for sign-in, saved reviews and feedback) your own Firebase project.

1. Install dependencies: `npm install`
2. Create `.env` from `.env.example` and set `GEMINI_API_KEY` (never commit this file).
3. Firebase: replace the values in `firebase-applet-config.json` with your own Firebase web app configuration, enable Google sign-in in Firebase Authentication, deploy `firestore.rules`, and set your admin email in `firestore.rules` and `src/firebase.ts`.
4. Start: `npm run dev` → open `http://localhost:3000`

Each analysis is one Gemini request with 9 videos; on the free tier, requests count against the API key's daily limit.

---

## Privacy and responsible use

- Uploaded videos are processed in memory and discarded after analysis; videos and file names are never stored.
- Videos are sent to the Google Gemini API for analysis. On the free tier, Google may use inputs to improve its products. Only analyse videos for which the people shown (or their guardians) have given consent.
- Possible meanings (Level 3) and support considerations (Level 4) are label-level literature summaries, not conclusions about the person in the clip, and were not evaluated.
- Reliability values come from YouTube test clips and apply only approximately to uploaded videos; per-action values rest on 5–22 test events.
- The Firebase web configuration in `firebase-applet-config.json` identifies the Firebase project and is not a secret; access is controlled by `firestore.rules`. The Gemini API key is never included in this repository.

---

## Version

Submitted version: release **v1.0** — `gemini-3.5-flash-lite`, prompt fingerprint `07409c838e`, November 2026.

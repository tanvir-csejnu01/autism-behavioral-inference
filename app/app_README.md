# ASD Behavioral Inference Analysis- a pilot project

Research prototype that applies the configuration evaluated in this project to new video clips. It identifies observable stimming actions with timestamps using Gemini, adds literature-based context from a knowledge base, shows how reliable each action was in held-out testing, and lets people review and give feedback on the results.

**Screening aid for review by a person. Not a diagnosis.** The app infers actions from observable movements only; it does not interpret emotions, needs or intentions.

---

## How to access the app

There are two ways to open the app. Both run the same code and the same analysis configuration (prompt fingerprint `07409c838e`).

| | 1. Live app (recommended) | 2. Google AI Studio share link |
|---|---|---|
| **Link** | `[https://autism-inference.ai.studio](https://autism-inference.ai.studio)` | `[https://ai.studio/apps/8f49c1ce-857c-4d11-9c99-963788db7bfa](https://ai.studio/apps/8f49c1ce-857c-4d11-9c99-963788db7bfa)`)` |
| **What it is** | A **remixed copy** of the app, published as a website on Google Cloud Run through the AI Studio Starter Tier | The **original app** in Google AI Studio, opened through AI Studio's share function |
| **How it runs** | Stand-alone website; works in any browser | Opens inside Google AI Studio |
| **Requires** | A Google account for analysis, saving reviews and feedback | A Google account to open AI Studio |
| **Use it for** | Normal use and grading | Backup if the live app is unavailable |

| | |
|---|---|
| **Source code** | This folder |
| **Experiment notebook** | [`../notebook/gemini_stimming_experiment_final.ipynb`](../notebook/gemini_stimming_experiment_final.ipynb) which follows which follows `..\notebook\pilot_experiment.ipnyb`|

### Why there are two versions

The original app is linked to the Google Cloud project that holds the project's Gemini API key. Publishing it from that project would have required a billing account. The project used **free resources only** (Gemini API free tier, no paid billing), so the app was **remixed** (copied) in Google AI Studio and the copy was published on the free **Starter Tier**. The original remains available through the share link as a backup.

Analysis results are identical in design for both versions: same model, prompt, examples, knowledge base and reliability data. Saved reviews and feedback are stored in the Firebase project of the version used, so if the two versions use different Firebase projects, their saved data is kept separately.

Anyone with their own Google Cloud project can deploy this code with AI Studio's **Publish** button or on any Node.js host (see *Run locally*).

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

## Configuration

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
Live app (remixed copy, Starter Tier) and original app (AI Studio share link) correspond to this version.

## Note: 
the source codes are published in this repository. If you need the code for learning, please send me an email to (`tahammad.cseua2026@gmail.com`)

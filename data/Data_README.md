# Autism Video Dataset — Preparation and Quality Assessment

## Dataset

| Source | Video/clip records | Labeled events |
|---|---:|---:|
| StimASD | 520 | 520 |
| SSBD | 75 | 133 |
| Interview (selected) | 40 | 40 |
| **Total** | **635** | **693** |

**Interview label definition:** `category` is the assigned **broad behavior category**; `bodypart` identifies the involved body region. They are not two separate behavior labels. Do not automatically equate interview categories with StimASD/SSBD's specific action classes.

## Files

- `data/videos.csv` — 635 video records (520 StimASD, 75 SSBD, 40 Interview). All interview source paths are retained; source_known indicates a locator is present, not that the video is accessible.
- `data/behavior_events.csv` — 693 annotation records (520 StimASD, 133 SSBD, 40 Interview). All interview labels and body parts are preserved exactly as annotated.
- `data/interview_annotation_review.csv` — contains candidate validity and review status. 33 candidates were within reported duration, 7 were outside. This is not proof that the timestamp interpretation is correct.
- `data/dataset_splits.csv` — preliminary grouped development/test/reserve/pending-review assignments. In other words, it contains preliminary splits; review group leakage and freeze test selection before training.
- `data/label_mapping.csv` — source labels and their scope.
- `data/timestamp_review_queue.csv` — unresolved intervals.
- `data/cross_dataset_overlap.csv` — shared StimASD/SSBD source groups.
- `data/video_access_manifest.csv` — video location information.
- `data/data_quality_assessment.csv`, `data/quality_report.json` — audit results.
- `timestamp_candidate_start_s` / `timestamp_candidate_end_s` preserve the interpreted interview timestamp candidates for **all 40** interview records, including those that are outside the reported clip duration.
- `original_start_excel` / `original_end_excel` preserve the original timestamp strings.
- `start_s` / `end_s` retain the earlier conservative values (blank for invalid candidates). **Do not treat candidate timestamps as verified ground truth** until video review.

## Dataset quality assessment

| Check | Result | Meaning |
|---|---:|---|
| Unique video IDs | Yes | No repeated record identifiers |
| Unique event IDs | Yes | No repeated annotation identifiers |
| Events without a matching video | 0 | All events join to `videos.csv` |
| Interview annotations included | 40 | User-provided categories and body parts retained |
| Interview candidate intervals within clip duration | 33/40 | 7 need correction or clarification |
| Interview intervals confirmed by watching footage | 0 documented | Do not claim independently verified timing |
| Published intervals passing automated checks | 478/653 | Provisional, not independently human-verified |
| Published intervals flagged | 175/653 | Review before accuracy evaluation |
| StimASD/SSBD shared source groups | 36 | Group together to prevent data leakage |
| Source-group split conflicts | 0 | No source group assigned to multiple splits |

### Timestamp interpretation

Interview Excel entries look like `00:02:00` in a column labeled seconds, despite clips lasting only a few seconds. A **candidate** interpretation is **2 seconds**, not 2 minutes. These candidates are included only for review. The original values are preserved. Confirm every interval by playing the video before using it as ground truth. Seven candidates do not fit the recorded clip duration and require correction.

### Other checks before experiments

1. Mount Google Drive and run `scripts/01_validate_dataset.py` to verify actual interview file paths. YouTube availability and processing permission must also be checked.
2. Resolve flagged timestamps. Confirm interview categories and timing against footage; record review and permission status.
3. Review the preliminary grouped splits and category coverage. Keep all segments from the same source video in one split. Interview clips remain `pending_review` until ready.
4. Run `scripts/02_export_references.py` to export **provisional published** references for development and test. Manually verify reference events before final accuracy claims.
5. Run the same Gemini model/settings/videos with general and structured prompts; store predictions separately and evaluate broad interview categories separately from specific published actions.

**Important:** The package contains metadata and annotations, **not the video files**. No clinical intent, emotion, or diagnosis should be inferred from these labels.

# Autism Behavior Video Dataset — Collection, Processing, and Data Dictionary

**Version:** 1.0  
**Date:** 2026-11-01  
**Purpose:** Prepare video metadata and behavior-event annotations for the next phase of video behavior analysis.

## 1. Dataset overview

Three datasets are represented in one common format.

| Dataset | Original source | Records in `videos.csv` | Events in `behavior_events.csv` | Notes |
|---|---|---:|---:|---|
| StimASD | Published StimASD workbook (`total` sheet) | 520 | 520 | One record represents a defined video segment. Several segments may come from one source video. |
| SSBD | Published SSBD URL list and XML annotations | 75 | 133 | One source video can have several annotated events. |
| Interview | Clips stored in Google Drive | 52 | 0 | 56 files were screened; four redundant copies were identified. Behavior review is not complete. |
| **Total** | | **647** | **653** | These are records, not 647 independent original videos. |

The source URLs for StimASD and SSBD have been reported accessible. **Accessible links do not mean video files have been downloaded or checked by this dataset package.** Interview clips are stored at:

`/content/drive/MyDrive/Autism Project/behavior_clips/`

Note: `videos.csv` contains 647 video/clip records, while `behavior_events.csv` contains 653 behavior events. The counts differ because one video can contain multiple behavior events, especially in SSBD. Interview clips have no finalized annotations yet.

## 2. Data collection

### 2.1 StimASD

1. Obtain the published StimASD Excel workbook (https://github.com/iris-zhaoyx/StimASD).
2. Read the **`total`** worksheet. It contains 520 clip records.
3. Keep the source URL, source-video time interval, category, body part, frame count, and other available fields.
4. We do **not** append the eight category worksheets to `total`. They repeat the same records.
5. Preserve original values when converting timestamps. Some Excel time cells use day fractions, while other cells use text formats.

### 2.2 SSBD

1. Obtain the published SSBD URL list and annotation XML files.
2. Match each XML annotation to its source video.
3. Extract the original behavior name and each annotated start/end interval.
4. Keep separate events when a source video has more than one annotated interval.
5. Preserve the original source URL and event times.

### 2.3 Interview clips

The interview files came from four Google Drive folders (`/content/drive/MyDrive/Autism Project/behavior_clips`):

- `difficulty_social_interaction`
- `lack_of_eye_contact`
- `repetitive_behaviors`
- `sensory_issues`

These folder names describe the original narrator-based grouping in the video description. **They are not verified visual behavior labels by the expert.**

## 3. Interview processing workflow

1. **Load and deduplicate.** Read all 56 video files and calculate a SHA-256 hash for each. Identical files share one `clip_id`. Keep each original folder association. The current screening report has 52 unique clips and four redundant file copies. Originally, there were total videos checked 68  and we removed total duplicates 14.
2. **Automated screening.** We used OpenCV to measure brightness, sharpness, resolution, estimated face visibility, and frame motion. These measurements help decide review order. They do not establish a behavior label. Low-motion clips are not automatically rejected.
3. **Save screening metadata.** Keep all 56 file records in `interviewed_all_screened_metadata.csv`. Preserve duplicates and motion estimates. Use `unverified_screened` for canonical files that have not been reviewed. Motion intervals are only hints.
4. **Human review.** A reviewer watches a clip, selects an observable action, marks start/end times, and writes a visual evidence note. A clip can contain several events or no target event. The review interface is designed to append decisions and retractions to a log rather than silently delete them.
5. **Validate annotations.** Check that timestamps fit inside the video, labels agree with category IDs, notes describe visible evidence, and events are not duplicated. Accepted events can enter the final event CSV. Rejected events go to a separate issues file.

**Current state:** The supplied unified dataset has **zero verified interview behavior events**. The workflow above describes the annotation procedure; it does not mean the review has been completed.

## 4. Unified dataset design

The unified package has six CSV files and a README (`https://drive.google.com/drive/folders/1Efv4SWBDgwrGxPhVEjMtzxTPqPZhckDB?usp=drive_link`):

```text
unified_autism_dataset/
├── videos.csv
├── behavior_events.csv
├── label_mapping.csv
├── interview_review_queue.csv
├── dataset_splits.csv
├── data_quality_report.csv
└── README.md
```

`video_id` connects video metadata to event records. One video may have zero, one, or several behavior events.

### 4.1 `videos.csv` — Video and clip metadata

**One row per defined StimASD segment, SSBD source video, or unique interview file.** Current rows: **647**.

| Column | Meaning |
|---|---|
| `video_id` | Unique record ID in the unified dataset. |
| `dataset` | Source dataset: `StimASD`, `SSBD`, or `Interview`. |
| `source_video_id` | Identifier of the original source video, where available. Used to group related clips. |
| `source_url` | Original online video link, when available. |
| `relative_path` | File path relative to the interview video root, where applicable. |
| `file_available` | Recorded file availability status. `unknown` does not mean unavailable. |
| `clip_duration_s` | Duration of the video unit represented by this row, in seconds. |
| `source_clip_start_s` | Start of a defined clip within its original source video, in seconds. May be empty. |
| `source_clip_end_s` | End of that clip within the original source video, in seconds. May be empty. |
| `frames` | Reported number of video frames. |
| `fps` | Frames per second, if known. |
| `persons_count` | Reported number of people. Empty means unknown, not zero. |
| `original_folder_category` | Original folder category for an interview clip. Not a verified action label. |
| `all_folder_categories` | All original folder categories associated with identical interview footage. |
| `file_sha256` | SHA-256 hash for detecting byte-identical files. Mainly used for interview clips. |
| `annotation_status` | Current review/provenance state, such as `published_unverified` or `pending_human_review`. |
| `split_group` | Grouping key for assigning related clips to the same dataset split. |
| `notes` | Extra source, conversion, or processing information. |

### 4.2 `behavior_events.csv` — Behavior annotations

**One row per annotated behavior interval.** Current rows: **653** (520 StimASD + 133 SSBD). No interview events have been added yet.

| Column | Meaning |
|---|---|
| `event_id` | Unique identifier for one annotated behavior event. |
| `video_id` | Links the event to `videos.csv`. |
| `dataset` | Dataset from which the event came. |
| `label` | Common behavior name, such as `arm_flapping`. |
| `original_label` | Original class ID or behavior name from the source dataset. |
| `bodypart` | Body part recorded by the source, if available. |
| `start_s` | Event start time in seconds, relative to the video unit in `videos.csv`. |
| `end_s` | Event end time in seconds, relative to that same video unit. |
| `source_start_s` | Event start position within the original source video, in seconds, where available. |
| `source_end_s` | Event end position within the original source video, in seconds, where available. |
| `annotation_source` | Origin of the annotation, such as the published StimASD or SSBD annotation. |
| `verification_status` | Whether the annotation has been independently reviewed. `published_unverified` is not a human recheck. |
| `time_status` | Timestamp validation result: `ok`, `timestamp_needs_conversion`, or `needs_time_review`. |
| `notes` | Original timestamp values and other conversion or review details. |

**Time example:** If a StimASD clip covers 20–25 seconds of a source video, its event may be recorded as `start_s = 0`, `end_s = 5`, with `source_start_s = 20`, `source_end_s = 25`. The first pair refers to the defined clip; the second pair refers to the original video.

### 4.3 `label_mapping.csv` — Common behavior names

**One row per original label mapping.** Current rows: **15**.

| Column | Meaning |
|---|---|
| `dataset` | Dataset that uses the original label. |
| `original_label` | Original numeric class or text category. |
| `canonical_label` | Common action name, when a direct mapping is supported. Empty for narrator-only categories. |
| `scope` | States whether the label describes an observable action or narrator context. |

**StimASD action classes:**

| ID | Common label |
|---:|---|
| 0 | `arm_flapping` |
| 1 | `finger_flicking` |
| 2 | `head_banging` |
| 3 | `spinning` |
| 4 | `toe_walking` |
| 5 | `beating_oneself` |
| 6 | `rocking_back_and_forth` |
| 7 | `hand_biting` |

SSBD includes `arm_flapping`, `head_banging`, and `spinning`. Interview folder names do not automatically map to these actions.

### 4.4 `interview_review_queue.csv` — Interview annotation queue

**One row per unique interview clip.** Current rows: **52**.

| Column | Meaning |
|---|---|
| `video_id` | Unique interview clip ID. |
| `relative_path` | Location under the interview video root. |
| `narrator_category` | Original folder label, not confirmed behavior. |
| `screening_status` | Review-queue status. |
| `selected_for_annotation` | Whether the clip is selected for detailed human annotation. Empty means not yet decided. |
| `reviewed_behavior` | Action entered after human review. Currently empty. |
| `review_start_s` | Human-marked action start time. Currently empty. |
| `review_end_s` | Human-marked action end time. Currently empty. |
| `reviewer_id` | Identifier of the person reviewing the clip. |
| `review_notes` | Observable evidence or uncertainty noted by the reviewer. |

This file is a **review queue**, not the final event dataset. A separate event table is needed if one clip contains multiple actions.

### 4.5 `dataset_splits.csv` — Train/development/test assignment

**One row per video record.** Current rows: **647**.

| Column | Meaning |
|---|---|
| `video_id` | Links to `videos.csv`. |
| `dataset` | Source dataset. |
| `source_video_id` | Original source-video identifier, where known. |
| `split_group` | Group used to keep related video records together. |
| `duplicate_check` | Reminder or status for cross-dataset duplicate checking. |
| `split` | Assigned subset: train, development, or test. **Currently empty.** |
| `notes` | Instructions or issues affecting split assignment. |

Do not assign splits randomly by row. Clips from the same original video must stay in one split. Check overlap between StimASD and SSBD first.

### 4.6 `data_quality_report.csv` — Dataset audit summary

**One row per audit metric.** Current rows: **8**.

| Column | Meaning |
|---|---|
| `metric` | Name of a dataset count or quality measure. |
| `value` | Its recorded value. |

Current metrics include total video/event rows, source-specific counts, timestamp review counts, and verified interview event count.

## 5. Original interview screening files

These files are **source/intermediate outputs**, not part of the six-file unified package.

### 5.1 `all_screened_metadata.csv` — All scanned interview files

**56 rows, including duplicate copies.**

| Column | Meaning |
|---|---|
| `file_id` | ID of this physical file record. |
| `clip_id` | Shared ID for byte-identical clips. |
| `file_path` | Full Google Drive file path. |
| `file_name` | Video filename. |
| `original_folder_category` | Folder where this file was found. |
| `all_folder_categories` | Folder categories associated with the same clip. |
| `sha256` | File content hash. |
| `is_canonical` | Whether this is the chosen record for its duplicate group. |
| `dup_group_size` | Number of identical copies in the group. |
| `canonical_path` | Path of the chosen canonical copy. |
| `file_size_bytes` | File size in bytes. |
| `readable` | Whether OpenCV could open the file. |
| `frames` | Frame count. |
| `fps` | Frames per second. |
| `duration(s)` | Full saved video duration in seconds. |
| `width` | Video width in pixels. |
| `height` | Video height in pixels. |
| `persons（num）` | Person count; empty when not verified. |
| `brightness_median` | Median brightness measure used for screening. |
| `sharpness_median` | Median image-sharpness measure used for screening. |
| `face_visible_ratio` | Estimated fraction of sampled frames with a detected face. Not proof of eye contact. |
| `motion_active_ratio` | Estimated share of sampled frames showing motion. |
| `motion_p95` | 95th percentile of the motion score. |
| `n_est_motion_segments` | Number of automatically estimated motion intervals. |
| `est_motion_segments_s` | Motion interval estimates in seconds; **not verified behavior times**. |
| `n_possible_cuts` | Estimated number of possible scene/camera cuts. |
| `quality_flags` | Automatic quality warnings. |
| `screening_tier` | Automatic screening priority/group. Not a behavior class. |
| `Source` | Source identifier for the interview files. |
| `annotation_status` | `unverified_screened` or `duplicate_not_independent` in the current file. |
| `annotation_provenance` | Method that produced the screening record. |

### 5.2 `duplicate_groups.csv` — Duplicate audit

**Seven rows covering three duplicate groups.**

| Column | Meaning |
|---|---|
| `clip_id` | Shared ID for identical footage. |
| `sha256` | Hash used to confirm byte-identical files. |
| `file_id` | Individual file record ID. |
| `file_path` | Location of that copy. |
| `original_folder_category` | Folder where that copy was found. |
| `is_canonical` | Marks the copy selected for the unified video table. |

The three groups contain 2, 3, and 2 copies. This produces **four redundant copies** beyond the three canonical records.

## 6. Processing rules

- Keep original source metadata and the common normalized values.
- Use **seconds** for all numeric event timestamps.
- Separate **source-video time** from **clip-relative time**.
- Do not turn general motion into a behavior label.
- Do not treat narrator categories as verified action classes.
- Do not invent missing person counts, labels, or timestamps.
- Keep multiple events from one video as separate rows.
- Keep duplicate and review information for traceability.
- Do not treat published annotations as independently reverified.

## 7. Current quality checks and limitations

| Check | Current result |
|---|---|
| Unified video/clip records | 647 |
| Published behavior events | 653 |
| Interview files screened | 56 |
| Unique interview clips | 52 |
| Redundant interview copies | 4 |
| StimASD events requiring timestamp conversion/review | 152 |
| SSBD events requiring time review | 22 |
| Verified interview behavior events | 0 |
| Train/development/test splits | Not yet assigned |
| Cross-dataset source-video overlap | Not yet fully resolved |

The timestamp flags are **review items**, not proof that the published annotations are incorrect. Video links have been reported accessible by the researcher, but retrieval and processing status should still be checked before model evaluation.

## 8. Dataset Preparation and Evaluation Checklist

| Step | Task | Evidence of Work | Status |
|---|---|---|---|
| 1. Check videos | Verify YouTube links and Google Drive files. | StimASD and SSBD YouTube links confirmed accessible by the user. Interview clips stored in `Autism Project/behavior_clips`. | Completed (user-confirmed) |
| 2. Check timestamps | Validate behavior start and end times. | Generated `behavior_events.csv` and `data_quality_report.csv`. Timestamp issues were identified and flagged. | Partially verified |
| 3. Review interview clips | Select relevant clips and annotate visible behaviors. | Generated `interview_visual_screening_review.csv` and `interview_review_queue.csv`. Final human-reviewed annotations are not yet confirmed. | Partially verified |
| 4. Remove overlap | Identify duplicate videos within and across datasets. | Generated `duplicate_groups.csv` for interview clips. StimASD–SSBD overlap verification is not yet documented. | Partially verified |
| 5. Divide dataset | Create development and test sets without source-video overlap. | `dataset_splits.csv` prepared. Final split assignments are pending. | Pending |
| 6. Test Gemini | Evaluate general and structured prompts using behavior labels and timestamps. | Gemini evaluation has not started. | Pending |

### Current Progress

- Video sources have been identified and organized.
- Unified dataset files have been created.
- Interview duplicate detection and automated screening are complete.
- Timestamp issues have been identified for review.
- Final interview annotations and cross-dataset overlap checks need confirmation.
- The next major tasks are dataset splitting and Gemini evaluation.

**Final distinction:** `videos.csv` tells us *which video or clip we have*. `behavior_events.csv` tells us *what action was annotated and when*. The screening and quality files tell us *what has been checked and what still needs review*.

# Autism Behavior Video Dataset — Collection, Processing, and Data Dictionary

**Version:** 2.0  
**Date:** 2026-11-21  
**Purpose:** Document the unified dataset, processing decisions, and quality checks before Gemini experiments.

## 1. Dataset overview

Three sources are combined into one dataset.

| Dataset | Original source | Records in `videos.csv` | Events in `behavior_events.csv` | Notes |
|---|---|---:|---:|---|
| StimASD | Published StimASD workbook (`total` sheet) | 520 | 520 | One record per defined segment; multiple segments may share a source video. |
| SSBD | Published video links and XML annotations | 75 | 133 | One video may contain several annotated intervals. |
| Interview | Selected clips stored in Google Drive | 40 | 40 | User-assigned `category` and `bodypart`; timestamps still need confirmation. |
| **Total** | | **635** | **693** | Counts represent records and annotations, not independent original videos. |

Interview root: `/content/drive/MyDrive/Autism Project/behavior_clips/`.

The number of events exceeds the number of video records because SSBD includes multiple events per video. Interview events represent **broad assigned categories**, whereas StimASD/SSBD events describe more specific actions. They should not be scored as equivalent labels without a validated mapping.

## 2. Data collection

### 2.1 StimASD

1. Read the published StimASD workbook's `total` worksheet (520 records), without appending the repeated category worksheets.
2. Preserve original URLs, source-video intervals, class IDs, body parts, and other metadata.
3. Keep original timestamp representations for review when conversion is ambiguous.

### 2.2 SSBD

1. Match published video URLs with XML annotation files (75 videos).
2. Retain each separately annotated behavior interval (133 events).
3. Preserve original behavior names and start/end times.

### 2.3 Interview clips

1. Screened 56 file records, identifying 52 unique clips and four redundant copies by file hash.
2. Selected 40 interview clips in the updated annotation spreadsheet; the other 12 unique clips are excluded from the current unified dataset.
3. Preserved `category` as the assigned **behavior label** and `bodypart` as the involved body region.
4. Kept interview video paths under the Google Drive root. Actual access must be tested in Colab.

## 3. Interview processing workflow

1. **Deduplication:** Use SHA-256 hashes to identify exact duplicate files; retain source metadata.
2. **Video screening:** Use OpenCV-derived quality and motion measures to prioritize review, not to assign behavior labels.
3. **Selection:** Retain the 40 selected clips from the latest interview annotation spreadsheet.
4. **Annotation import:** Add one category annotation record per selected clip, retaining `category`, `bodypart`, and original Excel time values.
5. **Timestamp review:** Keep candidate converted seconds separate from confirmed start/end times. Seven of 40 candidate intervals fall outside the recorded clip duration; none of the 40 has documented video-confirmed timing in the current package.

## 4. Unified dataset design

```text
autism_dataset_updated/
├── data/
│   ├── videos.csv
│   ├── behavior_events.csv
│   ├── label_mapping.csv
│   ├── interview_annotation_review.csv
│   ├── dataset_splits.csv
│   ├── data_quality_assessment.csv
│   ├── timestamp_review_queue.csv
│   ├── cross_dataset_overlap.csv
│   ├── video_access_manifest.csv
│   ├── interview_path_check.csv
│   ├── development_provisional_reference_events.csv
│   ├── test_provisional_reference_events.csv
│   └── quality_report.json
├── scripts/
│   ├── 01_validate_dataset.py
│   └── 02_export_references.py
└── README.md
```

`video_id` links `videos.csv` and `behavior_events.csv`. One video can have several events.

### 4.1 `videos.csv` — Video and clip metadata

**635 records.**

| Column | Meaning |
|---|---|
| `video_id` | Unique dataset record identifier. |
| `dataset` | StimASD, SSBD, or Interview. |
| `source_video_id` | Original source identifier, where known. |
| `source_url` | Online video URL, when available. |
| `relative_path` | Interview path relative to the Drive root. |
| `local_video_path` | Full interview file path in Colab, where available. |
| `clip_duration_s` | Duration of the represented clip/video. |
| `source_clip_start_s`, `source_clip_end_s` | Interval within the original source video. |
| `frames`, `fps`, `persons_count` | Available video properties. |
| `category`, `bodypart` | Assigned interview behavior category and involved body region, where present. |
| `split_group` | Source grouping for leakage-safe evaluation splits. |
| `annotation_status` | Annotation provenance/review status. |

### 4.2 `behavior_events.csv` — Behavior annotations

**693 records:** 520 StimASD + 133 SSBD + 40 Interview.

| Column | Meaning |
|---|---|
| `event_id` | Unique annotation record. |
| `video_id`, `dataset` | Related video and source. |
| `label` | Behavior/action label; interview values are broad `category` labels. |
| `original_label` | Original label from the source. |
| `bodypart` | Body region involved, if provided. |
| `start_s`, `end_s` | Candidate or source-provided interval in seconds relative to the video unit. |
| `source_start_s`, `source_end_s` | Original-video interval, when available. |
| `annotation_source` | Origin of the annotation. |
| `verification_status`, `time_status` | Review and timestamp-validation state. |
| `notes` | Source or conversion notes. |

An event row is an **annotation record**, not necessarily a separately verified action. Unconfirmed interview timestamps must not be treated as ground truth.

### 4.3 `label_mapping.csv` — Label definitions

**15 mapping records.** StimASD includes eight specific actions: arm flapping, finger flicking, head banging, spinning, toe walking, beating oneself, rocking, and hand biting. SSBD includes arm flapping, head banging, and spinning. Interview `category` values remain the user-assigned broad behavior labels; `bodypart` is a separate attribute, not another class.

### 4.4 `interview_annotation_review.csv` — Interview review

**40 records.** Retains interview paths, assigned categories, body parts, original Excel start/end values, candidate seconds, duration checks, and fields for confirmed intervals. Review flagged candidates against the video before evaluation.

### 4.5 `dataset_splits.csv` — Development/test assignment

**635 records.** Contains preliminary development, test, reserve, and pending-review assignments. The `split_group` keeps records sharing the same original source video in one split. These are preliminary splits; check video access, annotation quality, and class coverage before final evaluation.

### 4.6 `data_quality_assessment.csv` — Quality audit

Contains checks on identifiers, annotation/video links, timestamps, and source grouping. The accompanying `quality_report.json` stores machine-readable audit results.

### 4.7 Additional review and access files

| File | Purpose |
|---|---|
| `timestamp_review_queue.csv` | Records needing timestamp attention. |
| `cross_dataset_overlap.csv` | Shared original-video groups across StimASD and SSBD. |
| `video_access_manifest.csv` | Video URLs, local paths, and access-check fields. |
| `interview_path_check.csv` | Interview file-path verification list. |
| `development_provisional_reference_events.csv` | Provisional development references. |
| `test_provisional_reference_events.csv` | Provisional test references. |

## 5. Original interview screening files

The earlier screening used `all_screened_metadata.csv` and `duplicate_groups.csv` to retain file properties, SHA-256 hashes, duplicate membership, and automated video-quality measurements. These are **intermediate audit files**, not behavior ground truth. The final selected interview collection contains 40 clips.

## 6. Processing rules

- Preserve original source labels and timestamp values.
- Use seconds consistently for normalized intervals; keep original-video and clip-relative times distinct.
- Treat interview `category` as its assigned behavior label and `bodypart` as a separate feature.
- Do not automatically convert broad interview categories into StimASD/SSBD action classes.
- Do not infer behavior from motion scores alone.
- Keep original-video duplicates in the same evaluation split.
- Do not count published annotations as independently human-verified.
- Exclude unconfirmed or invalid timing from final timestamp accuracy calculations.

## 7. Current quality checks and limitations

| Check | Current result |
|---|---|
| Unified video/clip records | 635 |
| Annotation records | 693 |
| Selected interview clips | 40 |
| Unique video IDs | Passed |
| Unique event IDs | Passed |
| Events with no matching video | 0 |
| Interview candidate timestamps within clip duration | 33/40 |
| Interview candidate timestamps needing correction | 7/40 |
| Interview intervals confirmed by watching footage | 0 documented |
| Published intervals passing automated timing checks | 478/653 |
| Published intervals flagged for review | 175/653 |
| Shared StimASD/SSBD source-video groups | 36 |
| Source-group split conflicts | 0 |

**Limitations:** Passing an automated timestamp check does not prove the annotation is correct. Interview Excel times require visual confirmation, and video accessibility and permission to process videos with Gemini are not established by metadata alone. Broad interview categories and specific published action classes require separate evaluation or a justified mapping.

## 8. Dataset Preparation and Evaluation Checklist

| Step | Task | Evidence | Status |
|---|---|---|---|
| 1. Check videos | Verify video access and permitted use. | URLs and Drive paths recorded in access manifest. | Needs live verification |
| 2. Check timestamps | Validate behavior intervals. | Timing audit: 175 published intervals flagged; 7 interview candidates out of bounds. | Needs review |
| 3. Review interview clips | Retain and label selected clips. | 40 category/body-part annotations imported; time confirmation not documented. | Labels included; timing pending |
| 4. Remove overlap | Identify duplicate original footage. | 36 shared StimASD/SSBD source groups; grouped splits have no conflicts. | Grouping completed; footage verification may remain |
| 5. Divide dataset | Set development and test subsets. | Preliminary grouped assignments in `dataset_splits.csv`. | Preliminary |
| 6. Test Gemini | Compare general and structured prompts. | Provisional reference exports and validation scripts prepared. | Not started |

### Current progress

The three datasets have been combined into 635 video records and 693 annotation records. Before claiming model accuracy, confirm video access and permissions, resolve timestamp issues, verify reference annotations, and finalize the grouped evaluation splits. Then run Gemini on a small development pilot followed by the held-out test set.

### Experimental Design 
We plan to design our experiment in the following ways: 

| CSV File | Purpose | When Used |
|---|---|---|
| `videos.csv` | Contains 635 video records, their sources, and video paths/URLs. | Load videos into Gemini. |
| `behavior_events.csv` | Contains 693 labeled behavior events, including categories, body parts, and timestamps. | Compare Gemini predictions with reference annotations. |
| `dataset_splits.csv` | Identifies which videos belong to the development and test sets. | Select videos for fair evaluation. |

Other Supporting CSV Files

- `label_mapping.csv`: Interprets and standardizes labels across the three datasets.
- `timestamp_review_queue.csv`: Identifies timestamps requiring correction or confirmation.
- `data_quality_report.csv`: Records dataset quality checks and validation results.

```text
dataset_splits.csv
        |
        v
Select development or test videos
        |
        v
videos.csv
        |
        v
Locate and load selected videos
        |
        v
Gemini Video Analysis
(General Prompt vs. Structured Prompt)
        |
        v
behavior_events.csv
        |
        v
Compare predictions with reference annotations

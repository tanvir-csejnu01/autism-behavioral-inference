# Repository File Dictionary

## 1. File Inventory

| File | Purpose | Size (KB) |
|---|---|---:|
| `.gitignore` | Files excluded from Git version control. | 0.80 |
| `README.md` | Project overview, objectives and methodology. | 1.54 |
| `configs/app_config.json` | Model settings, prompting configuration and application reference knowledge. | 33.12 |
| `configs/app_reliability.json` | Application-level behavioral recognition reliability information. | 4.82 |
| `data/knowledge_base/behavior_inference_dataset.csv` | Enriched behavioral annotations with possible meanings and supporting references. | 808.93 |
| `data/knowledge_base/behavior_knowledge.csv` | Behavioral definitions, possible communicative meanings and literature references. | 9.46 |
| `data/processed/behavior_events_v2.csv` | Processed behavioral annotations with corrected timestamps. | 204.32 |
| `data/processed/dataset_splits_v2.csv` | Source-grouped training, development and testing assignments. | 29.40 |
| `data/processed/videos_clipfixed.csv` | Processed video metadata with corrected clip boundaries. | 245.50 |
| `data/raw/behavior_events.csv` | Original annotated behavioral events and timestamps. | 206.46 |
| `data/raw/videos.csv` | Original unified video metadata from StimASD, SSBD and interview clips. | 238.42 |
| `data/reference_examples/example_candidates_review.csv` | Reviewed candidates for few-shot reference examples. | 6.17 |
| `data/reference_examples/fewshot_examples.csv` | Selected reference examples for multimodal few-shot prompting. | 4.30 |
| `results/audit/audit_armflapping.csv` | Arm-flapping prediction cases identified for further review. | 2.88 |
| `results/evaluation/app_reliability.csv` | Action-specific evaluation and reliability results. | 1.15 |
| `results/evaluation/confusion_fewshot.csv` | Confusion analysis for multimodal few-shot prompting. | 0.43 |
| `results/predictions/predictions.csv` | Initial model prediction records. | 4.50 |
| `results/predictions/predictions_dev.csv` | Development-set predictions used for prompt optimization. | 232.48 |
| `results/predictions/predictions_pilot.csv` | Predictions from the pilot experiment. | 4.15 |
| `results/predictions/predictions_test.csv` | Final held-out test-set predictions. | 377.78 |
| `results/validation/data_validation_report.csv` | Dataset quality and validation results. | 1.14 |
| `results/validation/dev_subset_videos.csv` | Video records selected for development experiments. | 8.62 |
| `results/validation/label_spot_check.csv` | Behavioral annotation spot-check results. | 2.71 |
| `results/validation/test_set_videos.csv` | Video records selected for final testing. | 28.05 |

## 2. Dataset and Column Dictionary

### `data/knowledge_base/behavior_inference_dataset.csv`

Enriched behavioral annotations with possible meanings and supporting references.

- Records: 693
- Columns: 42

| Column | Data type | Missing | Missing (%) | Description |
|---|---|---:|---:|---|
| `event_id` | object | 0 | 0.00% | Unique annotated behavioral event identifier. |
| `video_id` | object | 0 | 0.00% | Unique video or clip record identifier. |
| `dataset` | object | 0 | 0.00% | Original dataset source. |
| `label` | object | 0 | 0.00% | Annotated or predicted behavioral action label. |
| `original_label` | object | 0 | 0.00% | Definition requires verification. |
| `bodypart` | object | 0 | 0.00% | Body part associated with the behavioral event. |
| `start_s` | float64 | 159 | 22.94% | Behavioral event start time within the clip, in seconds. |
| `end_s` | float64 | 159 | 22.94% | Behavioral event end time within the clip, in seconds. |
| `source_start_s` | float64 | 86 | 12.41% | Clip start time in the original source video. |
| `source_end_s` | float64 | 110 | 15.87% | Clip end time in the original source video. |
| `annotation_source` | object | 0 | 0.00% | Definition requires verification. |
| `verification_status` | object | 0 | 0.00% | Definition requires verification. |
| `time_status` | object | 0 | 0.00% | Definition requires verification. |
| `notes` | object | 0 | 0.00% | Definition requires verification. |
| `interval_valid` | bool | 0 | 0.00% | Definition requires verification. |
| `evaluation_eligible` | bool | 0 | 0.00% | Definition requires verification. |
| `timestamp_candidate_start_s` | float64 | 152 | 21.93% | Definition requires verification. |
| `timestamp_candidate_end_s` | float64 | 152 | 21.93% | Definition requires verification. |
| `timestamp_needs_review` | bool | 0 | 0.00% | Definition requires verification. |
| `original_start_excel` | object | 653 | 94.23% | Definition requires verification. |
| `original_end_excel` | object | 653 | 94.23% | Definition requires verification. |
| `candidate_within_duration` | object | 653 | 94.23% | Definition requires verification. |
| `clip_duration_s` | float64 | 0 | 0.00% | Clip duration in seconds. |
| `source_clip_start_s` | float64 | 86 | 12.41% | Definition requires verification. |
| `source_clip_end_s` | float64 | 110 | 15.87% | Definition requires verification. |
| `source_locator` | object | 0 | 0.00% | Definition requires verification. |
| `split` | object | 0 | 0.00% | Dataset partition assignment. |
| `split_group` | object | 0 | 0.00% | Source-video grouping used to prevent data leakage. |
| `source_known` | bool | 0 | 0.00% | Definition requires verification. |
| `source_access_verified` | bool | 0 | 0.00% | Definition requires verification. |
| `label_definition` | object | 0 | 0.00% | Definition of the behavioral label. |
| `inference_meaning` | object | 0 | 0.00% | Possible literature-supported behavioral meaning. |
| `reference_ids` | object | 0 | 0.00% | Definition requires verification. |
| `reference_titles` | object | 0 | 0.00% | Supporting literature titles. |
| `reference_urls` | object | 0 | 0.00% | Supporting literature URLs. |
| `inference_limitation` | object | 0 | 0.00% | Limitations of the behavioral interpretation. |
| `knowledge_status` | object | 0 | 0.00% | Definition requires verification. |
| `video_specific_action_description` | float64 | 693 | 100.00% | Definition requires verification. |
| `description_review_status` | object | 0 | 0.00% | Definition requires verification. |
| `possible_communicative_function` | object | 0 | 0.00% | Possible communicative function, not confirmed individual intention. |
| `communicative_function_reference_url` | object | 67 | 9.67% | Definition requires verification. |
| `communicative_function_status` | object | 0 | 0.00% | Definition requires verification. |

### `data/knowledge_base/behavior_knowledge.csv`

Behavioral definitions, possible communicative meanings and literature references.

- Records: 12
- Columns: 11

| Column | Data type | Missing | Missing (%) | Description |
|---|---|---:|---:|---|
| `label` | object | 0 | 0.00% | Annotated or predicted behavioral action label. |
| `label_definition` | object | 0 | 0.00% | Definition of the behavioral label. |
| `inference_meaning` | object | 0 | 0.00% | Possible literature-supported behavioral meaning. |
| `reference_ids` | object | 0 | 0.00% | Definition requires verification. |
| `reference_titles` | object | 0 | 0.00% | Supporting literature titles. |
| `reference_urls` | object | 0 | 0.00% | Supporting literature URLs. |
| `inference_limitation` | object | 0 | 0.00% | Limitations of the behavioral interpretation. |
| `knowledge_status` | object | 0 | 0.00% | Definition requires verification. |
| `possible_communicative_function` | object | 0 | 0.00% | Possible communicative function, not confirmed individual intention. |
| `communicative_function_reference_url` | object | 1 | 8.33% | Definition requires verification. |
| `communicative_function_status` | object | 0 | 0.00% | Definition requires verification. |

### `data/processed/behavior_events_v2.csv`

Processed behavioral annotations with corrected timestamps.

- Records: 693
- Columns: 22

| Column | Data type | Missing | Missing (%) | Description |
|---|---|---:|---:|---|
| `event_id` | object | 0 | 0.00% | Unique annotated behavioral event identifier. |
| `video_id` | object | 0 | 0.00% | Unique video or clip record identifier. |
| `dataset` | object | 0 | 0.00% | Original dataset source. |
| `label` | object | 0 | 0.00% | Annotated or predicted behavioral action label. |
| `original_label` | object | 0 | 0.00% | Definition requires verification. |
| `bodypart` | object | 0 | 0.00% | Body part associated with the behavioral event. |
| `start_s` | float64 | 152 | 21.93% | Behavioral event start time within the clip, in seconds. |
| `end_s` | float64 | 152 | 21.93% | Behavioral event end time within the clip, in seconds. |
| `source_start_s` | float64 | 86 | 12.41% | Clip start time in the original source video. |
| `source_end_s` | float64 | 110 | 15.87% | Clip end time in the original source video. |
| `annotation_source` | object | 0 | 0.00% | Definition requires verification. |
| `verification_status` | object | 0 | 0.00% | Definition requires verification. |
| `time_status` | object | 0 | 0.00% | Definition requires verification. |
| `notes` | object | 0 | 0.00% | Definition requires verification. |
| `interval_valid` | bool | 0 | 0.00% | Definition requires verification. |
| `evaluation_eligible` | bool | 0 | 0.00% | Definition requires verification. |
| `timestamp_candidate_start_s` | float64 | 152 | 21.93% | Definition requires verification. |
| `timestamp_candidate_end_s` | float64 | 152 | 21.93% | Definition requires verification. |
| `timestamp_needs_review` | bool | 0 | 0.00% | Definition requires verification. |
| `original_start_excel` | object | 653 | 94.23% | Definition requires verification. |
| `original_end_excel` | object | 653 | 94.23% | Definition requires verification. |
| `candidate_within_duration` | object | 653 | 94.23% | Definition requires verification. |

### `data/processed/dataset_splits_v2.csv`

Source-grouped training, development and testing assignments.

- Records: 635
- Columns: 5

| Column | Data type | Missing | Missing (%) | Description |
|---|---|---:|---:|---|
| `video_id` | object | 0 | 0.00% | Unique video or clip record identifier. |
| `dataset` | object | 0 | 0.00% | Original dataset source. |
| `split_group` | object | 0 | 0.00% | Source-video grouping used to prevent data leakage. |
| `split_v2` | object | 0 | 0.00% | Definition requires verification. |
| `split_seed` | int64 | 0 | 0.00% | Definition requires verification. |

### `data/processed/videos_clipfixed.csv`

Processed video metadata with corrected clip boundaries.

- Records: 635
- Columns: 32

| Column | Data type | Missing | Missing (%) | Description |
|---|---|---:|---:|---|
| `video_id` | object | 0 | 0.00% | Unique video or clip record identifier. |
| `dataset` | object | 0 | 0.00% | Original dataset source. |
| `source_video_id` | object | 40 | 6.30% | Definition requires verification. |
| `source_url` | object | 40 | 6.30% | Definition requires verification. |
| `relative_path` | object | 595 | 93.70% | Definition requires verification. |
| `file_available` | object | 0 | 0.00% | Definition requires verification. |
| `clip_duration_s` | float64 | 0 | 0.00% | Clip duration in seconds. |
| `source_clip_start_s` | float64 | 44 | 6.93% | Definition requires verification. |
| `source_clip_end_s` | float64 | 44 | 6.93% | Definition requires verification. |
| `frames` | int64 | 0 | 0.00% | Definition requires verification. |
| `fps` | float64 | 595 | 93.70% | Video frame sampling rate. |
| `persons_count` | float64 | 0 | 0.00% | Definition requires verification. |
| `original_folder_category` | object | 595 | 93.70% | Definition requires verification. |
| `all_folder_categories` | object | 595 | 93.70% | Definition requires verification. |
| `file_sha256` | object | 595 | 93.70% | Definition requires verification. |
| `annotation_status` | object | 0 | 0.00% | Definition requires verification. |
| `split_group` | object | 0 | 0.00% | Source-video grouping used to prevent data leakage. |
| `notes` | object | 0 | 0.00% | Definition requires verification. |
| `local_video_path` | object | 595 | 93.70% | Definition requires verification. |
| `interview_annotation_category` | object | 595 | 93.70% | Definition requires verification. |
| `interview_annotation_bodypart` | object | 595 | 93.70% | Definition requires verification. |
| `interview_annotation_duration_s` | float64 | 595 | 93.70% | Definition requires verification. |
| `interview_annotation_start_excel` | float64 | 595 | 93.70% | Definition requires verification. |
| `interview_annotation_end_excel` | float64 | 595 | 93.70% | Definition requires verification. |
| `interview_annotation_time_status` | object | 595 | 93.70% | Definition requires verification. |
| `split` | object | 0 | 0.00% | Dataset partition assignment. |
| `source_known` | bool | 0 | 0.00% | Definition requires verification. |
| `source_locator` | object | 0 | 0.00% | Definition requires verification. |
| `source_access_verified` | bool | 0 | 0.00% | Definition requires verification. |
| `source_access_note` | object | 0 | 0.00% | Definition requires verification. |
| `clip_fix` | object | 479 | 75.43% | Definition requires verification. |
| `clip_usable` | bool | 0 | 0.00% | Definition requires verification. |

### `data/raw/behavior_events.csv`

Original annotated behavioral events and timestamps.

- Records: 693
- Columns: 22

| Column | Data type | Missing | Missing (%) | Description |
|---|---|---:|---:|---|
| `event_id` | object | 0 | 0.00% | Unique annotated behavioral event identifier. |
| `video_id` | object | 0 | 0.00% | Unique video or clip record identifier. |
| `dataset` | object | 0 | 0.00% | Original dataset source. |
| `label` | object | 0 | 0.00% | Annotated or predicted behavioral action label. |
| `original_label` | object | 0 | 0.00% | Definition requires verification. |
| `bodypart` | object | 0 | 0.00% | Body part associated with the behavioral event. |
| `start_s` | float64 | 159 | 22.94% | Behavioral event start time within the clip, in seconds. |
| `end_s` | float64 | 159 | 22.94% | Behavioral event end time within the clip, in seconds. |
| `source_start_s` | float64 | 86 | 12.41% | Clip start time in the original source video. |
| `source_end_s` | float64 | 110 | 15.87% | Clip end time in the original source video. |
| `annotation_source` | object | 0 | 0.00% | Definition requires verification. |
| `verification_status` | object | 0 | 0.00% | Definition requires verification. |
| `time_status` | object | 0 | 0.00% | Definition requires verification. |
| `notes` | object | 0 | 0.00% | Definition requires verification. |
| `interval_valid` | bool | 0 | 0.00% | Definition requires verification. |
| `evaluation_eligible` | bool | 0 | 0.00% | Definition requires verification. |
| `timestamp_candidate_start_s` | float64 | 152 | 21.93% | Definition requires verification. |
| `timestamp_candidate_end_s` | float64 | 152 | 21.93% | Definition requires verification. |
| `timestamp_needs_review` | bool | 0 | 0.00% | Definition requires verification. |
| `original_start_excel` | object | 653 | 94.23% | Definition requires verification. |
| `original_end_excel` | object | 653 | 94.23% | Definition requires verification. |
| `candidate_within_duration` | object | 653 | 94.23% | Definition requires verification. |

### `data/raw/videos.csv`

Original unified video metadata from StimASD, SSBD and interview clips.

- Records: 635
- Columns: 30

| Column | Data type | Missing | Missing (%) | Description |
|---|---|---:|---:|---|
| `video_id` | object | 0 | 0.00% | Unique video or clip record identifier. |
| `dataset` | object | 0 | 0.00% | Original dataset source. |
| `source_video_id` | object | 40 | 6.30% | Definition requires verification. |
| `source_url` | object | 40 | 6.30% | Definition requires verification. |
| `relative_path` | object | 595 | 93.70% | Definition requires verification. |
| `file_available` | object | 0 | 0.00% | Definition requires verification. |
| `clip_duration_s` | float64 | 0 | 0.00% | Clip duration in seconds. |
| `source_clip_start_s` | float64 | 86 | 13.54% | Definition requires verification. |
| `source_clip_end_s` | float64 | 110 | 17.32% | Definition requires verification. |
| `frames` | int64 | 0 | 0.00% | Definition requires verification. |
| `fps` | float64 | 595 | 93.70% | Video frame sampling rate. |
| `persons_count` | float64 | 0 | 0.00% | Definition requires verification. |
| `original_folder_category` | object | 595 | 93.70% | Definition requires verification. |
| `all_folder_categories` | object | 595 | 93.70% | Definition requires verification. |
| `file_sha256` | object | 595 | 93.70% | Definition requires verification. |
| `annotation_status` | object | 0 | 0.00% | Definition requires verification. |
| `split_group` | object | 0 | 0.00% | Source-video grouping used to prevent data leakage. |
| `notes` | object | 0 | 0.00% | Definition requires verification. |
| `local_video_path` | object | 595 | 93.70% | Definition requires verification. |
| `interview_annotation_category` | object | 595 | 93.70% | Definition requires verification. |
| `interview_annotation_bodypart` | object | 595 | 93.70% | Definition requires verification. |
| `interview_annotation_duration_s` | float64 | 595 | 93.70% | Definition requires verification. |
| `interview_annotation_start_excel` | float64 | 595 | 93.70% | Definition requires verification. |
| `interview_annotation_end_excel` | float64 | 595 | 93.70% | Definition requires verification. |
| `interview_annotation_time_status` | object | 595 | 93.70% | Definition requires verification. |
| `split` | object | 0 | 0.00% | Dataset partition assignment. |
| `source_known` | bool | 0 | 0.00% | Definition requires verification. |
| `source_locator` | object | 0 | 0.00% | Definition requires verification. |
| `source_access_verified` | bool | 0 | 0.00% | Definition requires verification. |
| `source_access_note` | object | 0 | 0.00% | Definition requires verification. |

### `data/reference_examples/example_candidates_review.csv`

Reviewed candidates for few-shot reference examples.

- Records: 24
- Columns: 15

| Column | Data type | Missing | Missing (%) | Description |
|---|---|---:|---:|---|
| `label` | object | 0 | 0.00% | Annotated or predicted behavioral action label. |
| `video_id` | object | 0 | 0.00% | Unique video or clip record identifier. |
| `event_id` | object | 0 | 0.00% | Unique annotated behavioral event identifier. |
| `watch_link` | object | 0 | 0.00% | Definition requires verification. |
| `source_clip_start_s` | int64 | 0 | 0.00% | Definition requires verification. |
| `source_clip_end_s` | int64 | 0 | 0.00% | Definition requires verification. |
| `start_s` | int64 | 0 | 0.00% | Behavioral event start time within the clip, in seconds. |
| `end_s` | int64 | 0 | 0.00% | Behavioral event end time within the clip, in seconds. |
| `bodypart` | object | 0 | 0.00% | Body part associated with the behavioral event. |
| `label_correct` | object | 0 | 0.00% | Definition requires verification. |
| `confirmed_start_s` | int64 | 0 | 0.00% | Definition requires verification. |
| `confirmed_end_s` | int64 | 0 | 0.00% | Definition requires verification. |
| `clearly_visible` | object | 0 | 0.00% | Definition requires verification. |
| `reviewer` | object | 0 | 0.00% | Definition requires verification. |
| `notes` | object | 0 | 0.00% | Definition requires verification. |

### `data/reference_examples/fewshot_examples.csv`

Selected reference examples for multimodal few-shot prompting.

- Records: 16
- Columns: 15

| Column | Data type | Missing | Missing (%) | Description |
|---|---|---:|---:|---|
| `label` | object | 0 | 0.00% | Annotated or predicted behavioral action label. |
| `video_id` | object | 0 | 0.00% | Unique video or clip record identifier. |
| `event_id` | object | 0 | 0.00% | Unique annotated behavioral event identifier. |
| `watch_link` | object | 0 | 0.00% | Definition requires verification. |
| `source_clip_start_s` | int64 | 0 | 0.00% | Definition requires verification. |
| `source_clip_end_s` | int64 | 0 | 0.00% | Definition requires verification. |
| `start_s` | int64 | 0 | 0.00% | Behavioral event start time within the clip, in seconds. |
| `end_s` | int64 | 0 | 0.00% | Behavioral event end time within the clip, in seconds. |
| `bodypart` | object | 0 | 0.00% | Body part associated with the behavioral event. |
| `label_correct` | object | 0 | 0.00% | Definition requires verification. |
| `confirmed_start_s` | int64 | 0 | 0.00% | Definition requires verification. |
| `confirmed_end_s` | int64 | 0 | 0.00% | Definition requires verification. |
| `clearly_visible` | object | 0 | 0.00% | Definition requires verification. |
| `reviewer` | object | 0 | 0.00% | Definition requires verification. |
| `notes` | object | 0 | 0.00% | Definition requires verification. |

### `results/audit/audit_armflapping.csv`

Arm-flapping prediction cases identified for further review.

- Records: 17
- Columns: 9

| Column | Data type | Missing | Missing (%) | Description |
|---|---|---:|---:|---|
| `video_id` | object | 0 | 0.00% | Unique video or clip record identifier. |
| `reference` | object | 0 | 0.00% | Definition requires verification. |
| `link` | object | 0 | 0.00% | Definition requires verification. |
| `source_clip_start_s` | float64 | 0 | 0.00% | Definition requires verification. |
| `source_clip_end_s` | float64 | 0 | 0.00% | Definition requires verification. |
| `start_s` | float64 | 0 | 0.00% | Behavioral event start time within the clip, in seconds. |
| `end_s` | float64 | 0 | 0.00% | Behavioral event end time within the clip, in seconds. |
| `description` | object | 0 | 0.00% | Definition requires verification. |
| `flapping_visible` | float64 | 17 | 100.00% | Definition requires verification. |

### `results/evaluation/app_reliability.csv`

Action-specific evaluation and reliability results.

- Records: 16
- Columns: 11

| Column | Data type | Missing | Missing (%) | Description |
|---|---|---:|---:|---|
| `mode` | object | 0 | 0.00% | Definition requires verification. |
| `label` | object | 0 | 0.00% | Annotated or predicted behavioral action label. |
| `precision` | float64 | 0 | 0.00% | Proportion of predicted events correctly matched. |
| `recall` | float64 | 0 | 0.00% | Proportion of reference events correctly matched. |
| `f1` | float64 | 0 | 0.00% | Harmonic mean of precision and recall. |
| `f1_min` | float64 | 0 | 0.00% | Definition requires verification. |
| `f1_max` | float64 | 0 | 0.00% | Definition requires verification. |
| `label_recall_any_time` | float64 | 0 | 0.00% | Definition requires verification. |
| `n_test_events` | int64 | 0 | 0.00% | Definition requires verification. |
| `n_test_videos` | int64 | 0 | 0.00% | Definition requires verification. |
| `reliability` | object | 0 | 0.00% | Definition requires verification. |

### `results/evaluation/confusion_fewshot.csv`

Confusion analysis for multimodal few-shot prompting.

- Records: 8
- Columns: 11

| Column | Data type | Missing | Missing (%) | Description |
|---|---|---:|---:|---|
| `reference` | object | 0 | 0.00% | Definition requires verification. |
| `(none)` | int64 | 0 | 0.00% | Definition requires verification. |
| `arm_flapping` | int64 | 0 | 0.00% | Definition requires verification. |
| `beating_oneself` | int64 | 0 | 0.00% | Definition requires verification. |
| `finger_flicking` | int64 | 0 | 0.00% | Definition requires verification. |
| `hand_biting` | int64 | 0 | 0.00% | Definition requires verification. |
| `head_banging` | int64 | 0 | 0.00% | Definition requires verification. |
| `other_observable_action` | int64 | 0 | 0.00% | Definition requires verification. |
| `rocking_back_and_forth` | int64 | 0 | 0.00% | Definition requires verification. |
| `spinning` | int64 | 0 | 0.00% | Definition requires verification. |
| `toe_walking` | int64 | 0 | 0.00% | Definition requires verification. |

### `results/predictions/predictions.csv`

Initial model prediction records.

- Records: 10
- Columns: 20

| Column | Data type | Missing | Missing (%) | Description |
|---|---|---:|---:|---|
| `key` | object | 0 | 0.00% | Definition requires verification. |
| `video_id` | object | 0 | 0.00% | Unique video or clip record identifier. |
| `dataset` | object | 0 | 0.00% | Original dataset source. |
| `split` | object | 0 | 0.00% | Dataset partition assignment. |
| `split_group` | object | 0 | 0.00% | Source-video grouping used to prevent data leakage. |
| `prompt` | object | 0 | 0.00% | Experimental prompting condition. |
| `fps` | int64 | 0 | 0.00% | Video frame sampling rate. |
| `run` | int64 | 0 | 0.00% | Repeated experimental run identifier. |
| `model` | object | 0 | 0.00% | Gemini model identifier. |
| `media_resolution` | object | 0 | 0.00% | Definition requires verification. |
| `temperature` | float64 | 0 | 0.00% | Model generation temperature. |
| `time_offset_s` | float64 | 0 | 0.00% | Definition requires verification. |
| `clip_duration_s` | float64 | 0 | 0.00% | Clip duration in seconds. |
| `raw_output` | object | 0 | 0.00% | Original model-generated response. |
| `error` | float64 | 10 | 100.00% | Recorded inference or processing error. |
| `latency_s` | float64 | 0 | 0.00% | Model response latency in seconds. |
| `prompt_tokens` | int64 | 0 | 0.00% | Definition requires verification. |
| `output_tokens` | int64 | 0 | 0.00% | Definition requires verification. |
| `prompt_sha` | object | 0 | 0.00% | Definition requires verification. |
| `run_at` | object | 0 | 0.00% | Definition requires verification. |

### `results/predictions/predictions_dev.csv`

Development-set predictions used for prompt optimization.

- Records: 492
- Columns: 21

| Column | Data type | Missing | Missing (%) | Description |
|---|---|---:|---:|---|
| `key` | object | 0 | 0.00% | Definition requires verification. |
| `video_id` | object | 0 | 0.00% | Unique video or clip record identifier. |
| `dataset` | object | 0 | 0.00% | Original dataset source. |
| `split` | object | 0 | 0.00% | Dataset partition assignment. |
| `split_group` | object | 0 | 0.00% | Source-video grouping used to prevent data leakage. |
| `prompt` | object | 0 | 0.00% | Experimental prompting condition. |
| `prompt_version` | object | 0 | 0.00% | Version of the experimental prompt. |
| `prompt_sha` | object | 0 | 0.00% | Definition requires verification. |
| `fps` | int64 | 0 | 0.00% | Video frame sampling rate. |
| `run` | int64 | 0 | 0.00% | Repeated experimental run identifier. |
| `model` | object | 0 | 0.00% | Gemini model identifier. |
| `media_resolution` | object | 0 | 0.00% | Definition requires verification. |
| `temperature` | float64 | 0 | 0.00% | Model generation temperature. |
| `time_offset_s` | float64 | 0 | 0.00% | Definition requires verification. |
| `clip_duration_s` | float64 | 0 | 0.00% | Clip duration in seconds. |
| `raw_output` | object | 128 | 26.02% | Original model-generated response. |
| `error` | object | 433 | 88.01% | Recorded inference or processing error. |
| `latency_s` | float64 | 0 | 0.00% | Model response latency in seconds. |
| `prompt_tokens` | float64 | 59 | 11.99% | Definition requires verification. |
| `output_tokens` | float64 | 128 | 26.02% | Definition requires verification. |
| `run_at` | object | 0 | 0.00% | Definition requires verification. |

### `results/predictions/predictions_pilot.csv`

Predictions from the pilot experiment.

- Records: 10
- Columns: 21

| Column | Data type | Missing | Missing (%) | Description |
|---|---|---:|---:|---|
| `key` | object | 0 | 0.00% | Definition requires verification. |
| `video_id` | object | 0 | 0.00% | Unique video or clip record identifier. |
| `dataset` | object | 0 | 0.00% | Original dataset source. |
| `split` | object | 0 | 0.00% | Dataset partition assignment. |
| `split_group` | object | 0 | 0.00% | Source-video grouping used to prevent data leakage. |
| `prompt` | object | 0 | 0.00% | Experimental prompting condition. |
| `prompt_version` | object | 0 | 0.00% | Version of the experimental prompt. |
| `prompt_sha` | object | 0 | 0.00% | Definition requires verification. |
| `fps` | int64 | 0 | 0.00% | Video frame sampling rate. |
| `run` | int64 | 0 | 0.00% | Repeated experimental run identifier. |
| `model` | object | 0 | 0.00% | Gemini model identifier. |
| `media_resolution` | object | 0 | 0.00% | Definition requires verification. |
| `temperature` | float64 | 0 | 0.00% | Model generation temperature. |
| `time_offset_s` | float64 | 0 | 0.00% | Definition requires verification. |
| `clip_duration_s` | float64 | 0 | 0.00% | Clip duration in seconds. |
| `raw_output` | object | 0 | 0.00% | Original model-generated response. |
| `error` | float64 | 10 | 100.00% | Recorded inference or processing error. |
| `latency_s` | float64 | 0 | 0.00% | Model response latency in seconds. |
| `prompt_tokens` | int64 | 0 | 0.00% | Definition requires verification. |
| `output_tokens` | int64 | 0 | 0.00% | Definition requires verification. |
| `run_at` | object | 0 | 0.00% | Definition requires verification. |

### `results/predictions/predictions_test.csv`

Final held-out test-set predictions.

- Records: 714
- Columns: 21

| Column | Data type | Missing | Missing (%) | Description |
|---|---|---:|---:|---|
| `key` | object | 0 | 0.00% | Definition requires verification. |
| `video_id` | object | 0 | 0.00% | Unique video or clip record identifier. |
| `dataset` | object | 0 | 0.00% | Original dataset source. |
| `split` | object | 0 | 0.00% | Dataset partition assignment. |
| `split_group` | object | 0 | 0.00% | Source-video grouping used to prevent data leakage. |
| `prompt` | object | 0 | 0.00% | Experimental prompting condition. |
| `prompt_version` | object | 0 | 0.00% | Version of the experimental prompt. |
| `prompt_sha` | object | 0 | 0.00% | Definition requires verification. |
| `fps` | int64 | 0 | 0.00% | Video frame sampling rate. |
| `run` | int64 | 0 | 0.00% | Repeated experimental run identifier. |
| `model` | object | 0 | 0.00% | Gemini model identifier. |
| `media_resolution` | object | 0 | 0.00% | Definition requires verification. |
| `temperature` | float64 | 0 | 0.00% | Model generation temperature. |
| `time_offset_s` | float64 | 0 | 0.00% | Definition requires verification. |
| `clip_duration_s` | float64 | 0 | 0.00% | Clip duration in seconds. |
| `raw_output` | object | 3 | 0.42% | Original model-generated response. |
| `error` | object | 711 | 99.58% | Recorded inference or processing error. |
| `latency_s` | float64 | 0 | 0.00% | Model response latency in seconds. |
| `prompt_tokens` | float64 | 3 | 0.42% | Definition requires verification. |
| `output_tokens` | float64 | 3 | 0.42% | Definition requires verification. |
| `run_at` | object | 0 | 0.00% | Definition requires verification. |

### `results/validation/data_validation_report.csv`

Dataset quality and validation results.

- Records: 17
- Columns: 6

| Column | Data type | Missing | Missing (%) | Description |
|---|---|---:|---:|---|
| `layer` | object | 0 | 0.00% | Definition requires verification. |
| `check` | object | 0 | 0.00% | Definition requires verification. |
| `problems` | int64 | 0 | 0.00% | Definition requires verification. |
| `out_of` | int64 | 0 | 0.00% | Definition requires verification. |
| `result` | object | 0 | 0.00% | Definition requires verification. |
| `note` | object | 15 | 88.24% | Definition requires verification. |

### `results/validation/dev_subset_videos.csv`

Video records selected for development experiments.

- Records: 23
- Columns: 33

| Column | Data type | Missing | Missing (%) | Description |
|---|---|---:|---:|---|
| `video_id` | object | 0 | 0.00% | Unique video or clip record identifier. |
| `dataset` | object | 0 | 0.00% | Original dataset source. |
| `source_video_id` | object | 0 | 0.00% | Definition requires verification. |
| `source_url` | object | 0 | 0.00% | Definition requires verification. |
| `relative_path` | float64 | 23 | 100.00% | Definition requires verification. |
| `file_available` | object | 0 | 0.00% | Definition requires verification. |
| `clip_duration_s` | float64 | 0 | 0.00% | Clip duration in seconds. |
| `source_clip_start_s` | float64 | 0 | 0.00% | Definition requires verification. |
| `source_clip_end_s` | float64 | 0 | 0.00% | Definition requires verification. |
| `frames` | int64 | 0 | 0.00% | Definition requires verification. |
| `fps` | float64 | 23 | 100.00% | Video frame sampling rate. |
| `persons_count` | float64 | 0 | 0.00% | Definition requires verification. |
| `original_folder_category` | float64 | 23 | 100.00% | Definition requires verification. |
| `all_folder_categories` | float64 | 23 | 100.00% | Definition requires verification. |
| `file_sha256` | float64 | 23 | 100.00% | Definition requires verification. |
| `annotation_status` | object | 0 | 0.00% | Definition requires verification. |
| `split_group` | object | 0 | 0.00% | Source-video grouping used to prevent data leakage. |
| `notes` | object | 0 | 0.00% | Definition requires verification. |
| `local_video_path` | float64 | 23 | 100.00% | Definition requires verification. |
| `interview_annotation_category` | float64 | 23 | 100.00% | Definition requires verification. |
| `interview_annotation_bodypart` | float64 | 23 | 100.00% | Definition requires verification. |
| `interview_annotation_duration_s` | float64 | 23 | 100.00% | Definition requires verification. |
| `interview_annotation_start_excel` | float64 | 23 | 100.00% | Definition requires verification. |
| `interview_annotation_end_excel` | float64 | 23 | 100.00% | Definition requires verification. |
| `interview_annotation_time_status` | float64 | 23 | 100.00% | Definition requires verification. |
| `split` | object | 0 | 0.00% | Dataset partition assignment. |
| `source_known` | bool | 0 | 0.00% | Definition requires verification. |
| `source_locator` | object | 0 | 0.00% | Definition requires verification. |
| `source_access_verified` | bool | 0 | 0.00% | Definition requires verification. |
| `source_access_note` | object | 0 | 0.00% | Definition requires verification. |
| `clip_fix` | float64 | 23 | 100.00% | Definition requires verification. |
| `clip_usable` | bool | 0 | 0.00% | Definition requires verification. |
| `split_v2` | object | 0 | 0.00% | Definition requires verification. |

### `results/validation/label_spot_check.csv`

Behavioral annotation spot-check results.

- Records: 24
- Columns: 10

| Column | Data type | Missing | Missing (%) | Description |
|---|---|---:|---:|---|
| `event_id` | object | 0 | 0.00% | Unique annotated behavioral event identifier. |
| `video_id` | object | 0 | 0.00% | Unique video or clip record identifier. |
| `label` | object | 0 | 0.00% | Annotated or predicted behavioral action label. |
| `link` | object | 0 | 0.00% | Definition requires verification. |
| `source_clip_start_s` | float64 | 0 | 0.00% | Definition requires verification. |
| `source_clip_end_s` | float64 | 0 | 0.00% | Definition requires verification. |
| `start_s` | float64 | 0 | 0.00% | Behavioral event start time within the clip, in seconds. |
| `end_s` | float64 | 0 | 0.00% | Behavioral event end time within the clip, in seconds. |
| `label_correct` | float64 | 24 | 100.00% | Definition requires verification. |
| `times_ok` | float64 | 24 | 100.00% | Definition requires verification. |

### `results/validation/test_set_videos.csv`

Video records selected for final testing.

- Records: 79
- Columns: 34

| Column | Data type | Missing | Missing (%) | Description |
|---|---|---:|---:|---|
| `video_id` | object | 0 | 0.00% | Unique video or clip record identifier. |
| `dataset` | object | 0 | 0.00% | Original dataset source. |
| `source_video_id` | object | 0 | 0.00% | Definition requires verification. |
| `source_url` | object | 0 | 0.00% | Definition requires verification. |
| `relative_path` | float64 | 79 | 100.00% | Definition requires verification. |
| `file_available` | object | 0 | 0.00% | Definition requires verification. |
| `clip_duration_s` | float64 | 0 | 0.00% | Clip duration in seconds. |
| `source_clip_start_s` | float64 | 0 | 0.00% | Definition requires verification. |
| `source_clip_end_s` | float64 | 0 | 0.00% | Definition requires verification. |
| `frames` | int64 | 0 | 0.00% | Definition requires verification. |
| `fps` | float64 | 79 | 100.00% | Video frame sampling rate. |
| `persons_count` | float64 | 0 | 0.00% | Definition requires verification. |
| `original_folder_category` | float64 | 79 | 100.00% | Definition requires verification. |
| `all_folder_categories` | float64 | 79 | 100.00% | Definition requires verification. |
| `file_sha256` | float64 | 79 | 100.00% | Definition requires verification. |
| `annotation_status` | object | 0 | 0.00% | Definition requires verification. |
| `split_group` | object | 0 | 0.00% | Source-video grouping used to prevent data leakage. |
| `notes` | object | 0 | 0.00% | Definition requires verification. |
| `local_video_path` | float64 | 79 | 100.00% | Definition requires verification. |
| `interview_annotation_category` | float64 | 79 | 100.00% | Definition requires verification. |
| `interview_annotation_bodypart` | float64 | 79 | 100.00% | Definition requires verification. |
| `interview_annotation_duration_s` | float64 | 79 | 100.00% | Definition requires verification. |
| `interview_annotation_start_excel` | float64 | 79 | 100.00% | Definition requires verification. |
| `interview_annotation_end_excel` | float64 | 79 | 100.00% | Definition requires verification. |
| `interview_annotation_time_status` | float64 | 79 | 100.00% | Definition requires verification. |
| `split` | object | 0 | 0.00% | Dataset partition assignment. |
| `source_known` | bool | 0 | 0.00% | Definition requires verification. |
| `source_locator` | object | 0 | 0.00% | Definition requires verification. |
| `source_access_verified` | bool | 0 | 0.00% | Definition requires verification. |
| `source_access_note` | object | 0 | 0.00% | Definition requires verification. |
| `clip_fix` | float64 | 79 | 100.00% | Definition requires verification. |
| `clip_usable` | bool | 0 | 0.00% | Definition requires verification. |
| `split_v2` | object | 0 | 0.00% | Definition requires verification. |
| `youtube_status` | int64 | 0 | 0.00% | Definition requires verification. |

## 3. Data Usage

- Training records provide reference examples.
- Development records support prompt optimization.
- Testing records support held-out evaluation.
- Possible behavioral meanings require contextual and human verification.
- The system is a research prototype, not a clinical diagnostic tool.
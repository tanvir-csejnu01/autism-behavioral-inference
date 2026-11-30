
# Behavioral Inference and Review System for Autistic Individuals

## Project Information

**Research Title:** Generating Timestamped Action Descriptions in Autism Video Clips Using Structured Prompting

**Course:** CS551 – Automated Data Science  
**Institution:** The University of Alabama

**Live Application:** https://autism-inference.ai.studio (temporary for 90 days, then it will be transferred to anothe domain)

## Research Overview

This project investigates timestamped action identification in autism video clips using structured prompting and knowledge-augmented multimodal learning with Gemini.

The research integrates three annotated video data sources, assesses dataset quality, and compares general, structured, and multimodal few-shot prompting under controlled experimental conditions. Based on the experimental findings, a web application was developed to identify observable actions, generate timestamped descriptions, provide literature-based behavioral information, and support human review.

## Objectives

1. Curate, integrate, and assess annotated autism video datasets.
2. Compare general, structured, and multimodal few-shot prompting.
3. Evaluate action identification, temporal localization, and model reliability.
4. Develop a knowledge-augmented behavioral inference and human review application.

## Research Contributions

- A unified annotated dataset integrating three video data sources.
- A controlled experimental framework for comparing prompting methods.
- An evidence-based evaluation of model performance, uncertainty, and limitations.
- A behavioral knowledge base containing action definitions, visual cues, possible behavioral meanings, and literature references.
- A web-based application supporting timestamped action identification, behavioral information, and human feedback.

## Dataset

| Source | Video records | Annotated events |
|---|---:|---:|
| StimASD | 520 | 520 |
| SSBD | 75 | 133 |
| Interview clips | 40 | 40 |
| **Total** | **635** | **693** |

The unified dataset was assessed for completeness, validity, uniqueness, consistency, data leakage, and representativeness.

Detailed dataset information is provided in `Data_README.md` and `Dataset_Documentation_v2.md`.

## Research Methodology

The research follows an offline experimental process and an online application deployment process.

### Offline Research

1. Dataset collection and integration.
2. Data preparation and quality assessment.
3. Source-grouped dataset splitting.
4. Behavioral reference knowledge construction.
5. Pilot experiments and prompt refinement.
6. Multimodal few-shot example selection.
7. Held-out experimental evaluation.
8. Performance, robustness, and error analysis.
9. Final model configuration and knowledge base preparation.

### Online Application

1. User provides a video clip.
2. Gemini analyzes the video using structured prompting and reference examples.
3. Generated actions and timestamps are checked.
4. Behavioral information is retrieved from the knowledge base.
5. A structured behavioral inference report is generated.
6. Users review the results and provide feedback.

## Experimental Setup

| Configuration | Description |
|---|---|
| Model | Gemini 3.5 Flash Lite |
| Learning approach | In-context learning |
| Prompting conditions | General, structured, and multimodal few-shot |
| Reference examples | 8 labeled video clips |
| Development subset | 23 clips |
| Held-out test set | 79 clips |
| Temperature | 0 |
| Frame sampling | 2 FPS |
| Repeated runs | 3 per clip per condition |
| Total test API calls | 711 |
| Primary metric | Event-level F1 at tIoU ≥ 0.5 |
| Statistical evaluation | Source-grouped paired bootstrap, 2,000 resamples |

Gemini was used as a fixed pretrained model. No model weights were trained or fine-tuned.

## Experimental Results

| Measure | General | Structured | Few-shot |
|---|---:|---:|---:|
| Precision | 0.257 | 0.177 | 0.262 |
| Recall | 0.122 | 0.173 | 0.270 |
| F1 | 0.166 | 0.175 | 0.266 |
| Action recognition regardless of timing | 22.8% | 34.2% | 41.8% |
| Calls with no events | 70.9% | 41.4% | 21.1% |
| Repeated-run agreement | 70% | 79% | 80% |

Few-shot prompting achieved the highest F1 across the tested conditions. Structured prompting alone did not reliably improve F1, while adding labeled video examples produced a supported improvement under the selected experimental configuration.

Additional analyses include:

- Prompt component ablation.
- Sensitivity to temporal-overlap thresholds.
- Development and test performance comparison.
- Repeated-run consistency.
- Performance by clip duration.
- Action-specific reliability and error analysis.

Detailed experimental results and statistical analyses are provided in the experimental notebook and final project report.

## Overall Application Architecture

The following diagram illustrates the overall application workflow, including user interaction, video analysis, knowledge-augmented behavioral reporting, and human review.

<p align="center">
  <img src="docs/figures/download.svg"
       alt="Overall Application Architecture"
       width="100%">
</p>

<p align="center">
  <em>Figure 1. Overall architecture of the behavioral inference and review system.</em>
</p>

## Behavioral Inference Framework

The application organizes its output into four levels.

| Level | Description |
|---|---|
| Level 1: Action identification | Observable actions, timestamps, body parts, and visual descriptions |
| Level 2: Behavioral classification | Mapping identified actions to behavioral categories |
| Level 3: Possible communicative meaning | Literature-based explanations of possible behavioral meanings |
| Level 4: Support considerations | Contextual checks and literature-based support information |

The quantitative evaluation focuses on action labels and timestamps at Level 1. The remaining levels provide supplementary knowledge-based information and were not independently validated.

## Application Deployment

The application was developed using Google AI Studio and the Gemini API.

**Application URL:** https://autism-inference.ai.studio

Main application features:

- Video upload and YouTube video analysis.
- Timestamped action descriptions.
- Interactive video timeline.
- Behavioral knowledge base.
- Action-specific reliability information.
- Four-level behavioral inference reports.
- Human review and feedback.
- Report generation and export.

## Repository Structure

| Directory | Description |
|---|---|
| `data/` | Raw, processed, and reference datasets |
| `notebooks/` | Data preparation and experimental notebooks |
| `results/` | Predictions, evaluation, validation, and error analysis |
| `configs/` | Model and application configurations |
| `app/` | Google AI Studio application source code |
| `docs/` | Research documentation, methodology, and figures |
| `reports/` | Project reports, proposal, and presentations |

## Reproducibility

The repository includes the datasets, experimental notebooks, model configurations, saved predictions, evaluation results, and application source code prepared for project submission.

To reproduce the experimental workflow:

1. Review the dataset documentation.
2. Configure the dataset and output paths in the notebooks.
3. Install the required Python dependencies.
4. Configure a valid Gemini API key.
5. Run the data preparation and validation steps.
6. Execute the experimental notebook in sequential order.
7. Generate evaluation results and application configurations.

Saved predictions and evaluation outputs can also be reviewed without repeating all Gemini API calls.

API usage limits, video availability, and model updates may affect reproduction.

## Project Deliverables

| Deliverable | Repository location |
|---|---|
| Dataset and reference knowledge | `data/` |
| Dataset documentation | `docs/` |
| Experimental notebooks | `notebooks/` |
| Experimental results | `results/` |
| Model configurations | `configs/` |
| Application source code | `app/` |
| Final project report | `reports/` |
| Final presentation | `reports/` |
| Working prototype | https://autism-inference.ai.studio |

## Limitations

- Limited action recognition accuracy, even under few-shot prompting.
- Small numbers of test events for individual actions.
- Variability across repeated model runs.
- Limited evaluation of temporal localization in longer videos.
- No quantitative validation on home videos or interview clips.
- Possible behavioral meanings and support considerations were not independently evaluated.

## Ethical Considerations

This system is a research prototype, not a clinical diagnostic or safety-monitoring tool. Possible behavioral meanings require individual context and human verification.

The application does not establish an individual's emotions, intentions, or medical condition from video observations.

Private participant data are not intended for public release. Video processing and sharing must follow applicable permissions and privacy requirements.

## References

The literature references, dataset citations, and methodological details are included in the final project report and behavioral knowledge base.

# Behavioral Inference and Review System for Autistic Individuals

## Research Overview

The objectives were to test the feasibility of the application; integrate and assess three annotated data sources; compare prompting methods under controlled conditions; and develop a web application for reviewing actions and associated literature-based information. In other words, this project investigates timestamped action identification in autism video clips using structured prompting and knowledge-augmented multimodal learning with Gemini.

## Objectives

1. Curate and integrate annotated autism video datasets.
2. Compare general, structured, and multimodal few-shot prompting.
3. Develop a knowledge-augmented behavioral inference
   and human review application.

## Dataset

| Source | Video records | Annotated events |
|---|---:|---:|
| StimASD | 520 | 520 |
| SSBD | 75 | 133 |
| Interview clips | 40 | 40 |
| Total | 635 | 693 |

## Repository Structure

- `data/` - Dataset and behavioral reference knowledge (detailed dataset description is included in `Data_README.md` and `Dataset_Documentation_v2.md`
- `notebooks/` - Data preparation and experimental notebooks
- `results/` - Predictions, evaluation and validation
- `configs/` - Model and application configurations
- `app/` - Google AI Studio application source code
- `docs/` - Research and dataset documentation
- `reports/` - Project reports and presentations

## Research Methodology

- Dataset integration and quality assessment
- Source-grouped dataset splitting
- General zero-shot prompting
- Structured zero-shot prompting
- Multimodal few-shot prompting
- Temporal action evaluation
- Knowledge-augmented behavioral inference
- Human review

## Overall Application Architecture
This architectural diagram shows the overall use-case of the application. 
![Overall Application Architecture](docs/figures/download.svg)

## Ethical Considerations

This system is a research prototype, not a clinical
diagnostic tool. Possible behavioral meanings require
individual context and human verification.

Private participant data are not intended for public release.

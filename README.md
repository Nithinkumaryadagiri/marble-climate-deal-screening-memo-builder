# Marble Climate Deal Screening Memo Builder

Synthetic learning project. This repository uses synthetic demo data only and was built for learning and portfolio practice. It is not production software and contains no real company, customer or employee data.

## Purpose

Climate deal screening scores and memo sections for partner discussion and diligence planning.

## Features

- Scores climate deals on market, impact, traction, team, defensibility and capital efficiency criteria
- Separates evidence strength from score so weak proof is visible before partner discussion
- Builds memo sections covering thesis, evidence, risks, open questions and next diligence steps
- Ranks deals into advance, validate and park recommendations with transparent thresholds
- Exports a plain text screening memo that can be pasted into CRM or partner notes

## How to run

```bash
python3 main.py
```

## How to test

```bash
python3 -m unittest test_main.py -v
```

## Architecture

```mermaid
flowchart LR
    A[Deal intake notes] --> B[Clean and validate criteria]
    B[Clean and validate criteria] --> C[Weighted screening score]
    C[Weighted screening score] --> D[Evidence strength check]
    D[Evidence strength check] --> E[Memo sections]
    E[Memo sections] --> F[Partner screening pack]
```

Input records are normalised first, then grouped or scored with deterministic rules. Flags and summaries are produced as separate outputs for human review, so calculations stay auditable.

## Files

- `main.py` contains the deterministic standard library implementation and demo.
- `test_main.py` contains three unit tests for the core logic.
- `ARCHITECTURE.md` explains design choices, data flow and limitations.
- `config.json` holds the small set of review thresholds and settings.

## Limitations

- Demo data is synthetic and small, so results show logic rather than real program performance.
- Excel, Sheets or CRM tools remain the review surface, this code supports clean inputs and checks.
- A real deployment would need access control, audit history, backups and owner approval.

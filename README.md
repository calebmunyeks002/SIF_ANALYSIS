# VitalAsset — AI-Based Medical Equipment Utilization & Maintenance Risk Monitoring System

**Team:** Vita Analytics  
**Project Duration:** Weeks 7–12  
**Project Type:** AI-powered healthcare equipment monitoring and maintenance risk analytics

---

## 1. Project Overview

**VitalAsset** is an AI-based medical equipment utilization and maintenance risk monitoring system designed to help healthcare stakeholders identify equipment that may require attention before breakdowns or operational disruptions occur.

The project combines data engineering, predictive analytics, risk detection, and an interactive dashboard into one integrated decision-support system.

The intended workflow is:

**Data Sources → ETL & Validation → Feature Engineering → Risk Models → Dashboard & Alerts → Operational Decision-Making**

The project is being developed as a focused MVP with an emphasis on defensible data, measurable model performance, clear risk communication, and a stable live demonstration.

---

## 2. Problem Statement

Medical equipment availability and reliability are important to healthcare operations. When equipment breakdowns or utilization discrepancies are identified only after they become operational problems, maintenance teams may have limited time to respond.

VitalAsset aims to support a more proactive approach by combining equipment utilization information, maintenance-related features, discrepancy signals, and predictive modeling to identify assets that may require attention.

The system is intended to help stakeholders move from reactive equipment management toward data-supported risk monitoring.

---

## 3. Project Objectives

The main objectives are to:

- Build a reliable facility-equipment data pipeline.
- Acquire and validate relevant healthcare and equipment datasets.
- Engineer usage, maintenance-interval, and reporting-discrepancy features.
- Establish a baseline statistical model.
- Develop a breakdown-risk prediction model.
- Develop usage-discrepancy detection logic.
- Build an interactive equipment risk dashboard.
- Surface risk levels, discrepancies, and alerts clearly.
- Integrate model outputs into the dashboard.
- Deploy a stable demonstration version.
- Maintain reproducibility through versioning, environment management, and testing.

---

## 4. Data Sources

The project plan identifies the following principal data sources:

### Kenya Health Facility Census (KHFC)

Used as a healthcare facility information source and part of the facility-equipment data foundation.

### C-MAPSS

Used as an equipment/maintenance-related dataset for predictive maintenance and risk-model development.

### Incident-Grounded Scenario Dataset

A scenario dataset will also be developed to connect the project's analytical scenarios to cited incidents. The scenario data is intended to complement the primary datasets and provide a defensible basis for the project use cases.

> **Note:** Dataset assumptions, citations, and data lineage should be documented alongside the actual datasets used in the implementation.

---

## 5. System Architecture

The planned architecture consists of five major layers:

```text
┌─────────────────────────────────────────────┐
│                DATA SOURCES                 │
│        KHFC | C-MAPSS | Scenario Data       │
└──────────────────────┬──────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────┐
│           DATA ENGINEERING / ETL             │
│     Ingestion → Cleaning → Validation        │
│       → Schema → Unified Dataset             │
└──────────────────────┬──────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────┐
│             FEATURE ENGINEERING             │
│ Usage Trends | Maintenance Intervals        │
│ Reporting Discrepancies | Feature Selection │
└──────────────────────┬──────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────┐
│              ML / RISK ENGINE               │
│ Baseline Model | Breakdown Risk Prediction  │
│ Usage-Discrepancy Detection                 │
└──────────────────────┬──────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────┐
│          VITALASSET DASHBOARD               │
│ KPIs | Charts | Tables | Risk Indicators    │
│ Alerts | Discrepancy Flags | Model Output   │
└─────────────────────────────────────────────┘
```

---

## 6. Core Analytical Components

### 6.1 Data Engineering

The data engineering component is responsible for:

- Dataset acquisition.
- Data validation.
- Data ingestion.
- Cleaning and transformation.
- Unified facility-equipment dataset creation.
- Data lineage documentation.
- Reproducible dataset generation.

### 6.2 Feature Engineering

Core planned features include:

- Equipment usage trends.
- Maintenance intervals.
- Reporting-discrepancy signals.
- Validated model features.

Feature engineering will be performed collaboratively between the Data Engineer and ML Engineer.

### 6.3 Risk Modeling

The ML component will include:

1. **Baseline statistical model**  
   Provides a reference point and sanity-check floor for model performance.

2. **Breakdown-risk prediction model**  
   Produces a risk prediction that can be consumed by the dashboard.

3. **Usage-discrepancy detection logic**  
   Identifies unusual discrepancies in reported or observed equipment usage.

The model outputs should be evaluated honestly against the available data and documented success metrics.

---

## 7. Dashboard

The VitalAsset dashboard is the primary user-facing component of the system.

The planned dashboard will provide:

- Equipment risk views.
- Charts and trends.
- Data tables.
- Severity/risk indicators.
- Discrepancy flags.
- Alerts.
- Model output visualization.
- Facility/equipment context.

### Technology

The project plan identifies:

- **Streamlit** or another lightweight web framework for the application.
- **Plotly** or similar charting libraries for visualization.

Streamlit is being used as the preferred dashboard framework because it supports rapid development of interactive analytical applications in Python.

### Dashboard Development Strategy

The dashboard will be developed progressively:

```text
UX Wireframes
     ↓
Dashboard Shell & Navigation
     ↓
Risk View Components
     ↓
Mock Model/API Integration
     ↓
Alert & Discrepancy Components
     ↓
Live Model Integration
     ↓
UI/UX Polish
     ↓
Demo Deployment
```

Using mock model output early allows frontend/dashboard development to continue while the ML model is being developed.

---

## 8. Risk Visualization Principles

The dashboard should make risk understandable without requiring users to interpret technical model outputs.

The interface should distinguish between:

- Normal/low-risk equipment.
- Equipment requiring monitoring.
- Equipment requiring attention.
- High-risk equipment requiring urgent review.

The visualization design should balance:

- Risk severity.
- Equipment utilization.
- Maintenance status.
- Breakdown indicators.
- Reporting discrepancies.
- Facility/equipment context.

The goal is to provide an operational decision-support interface rather than a collection of disconnected charts.

---

## 9. Team Responsibilities

| Role | Primary Responsibility |
|---|---|
| Solutions Engineer / Data Analyst | Problem definition, data strategy, business translation, success metrics, documentation |
| Data Engineer | Data acquisition, ETL, validation, feature engineering, database/data structure |
| ML Engineer | Risk prediction, discrepancy detection, model evaluation |
| Dashboard / Frontend Engineer | Dashboard UI, risk views, charts, alerts, model-output integration |
| DevOps Engineer | CI/CD, environments, versioning, deployment, integration testing |

---

## 10. Development Roadmap

### Week 7 — Foundation

- Finalize MVP scope.
- Define success metrics.
- Acquire and validate KHFC and C-MAPSS datasets.
- Define modeling approach.
- Design dashboard UX wireframes.
- Establish repository and development environment.

### Week 8 — Data Pipeline & Prototype

- Build ingestion pipeline.
- Clean and validate data.
- Produce unified facility-equipment dataset.
- Perform exploratory analysis.
- Develop baseline statistical model.
- Build dashboard shell and static mock-up.
- Establish CI pipeline and development environment.

### Week 9 — Feature Engineering & Risk View

- Engineer usage-trend features.
- Engineer maintenance-interval features.
- Engineer reporting-discrepancy features.
- Perform feature selection.
- Run initial model training.
- Build risk-view charts and tables.
- Establish data and artifact versioning.

### Week 10 — Model & Dashboard Integration

- Train and tune breakdown-risk model.
- Develop discrepancy detection logic.
- Evaluate model against target metrics.
- Connect dashboard to model output through a mock API.
- Build alert and flag components.
- Develop model-serving and logging foundations.

### Week 11 — Full Integration

- Finalize predictive model.
- Produce model evaluation report.
- Integrate live model output into the dashboard.
- Polish dashboard UI/UX.
- Deploy the integrated application.
- Perform end-to-end integration testing.

### Week 12 — Final Demonstration

- Validate the complete data pipeline.
- Refresh and validate demonstration data.
- Finalize the model validation report.
- Complete dashboard stability checks.
- Prepare the final presentation and live demo.
- Verify deployment.
- Maintain a rollback/local fallback plan.
- Package final submission materials.

---

## 11. Repository Structure

A recommended repository structure is:

```text
VitalAsset/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── README.md
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_feature_engineering.ipynb
│   └── 03_model_evaluation.ipynb
│
├── src/
│   ├── ingestion/
│   ├── preprocessing/
│   ├── features/
│   ├── models/
│   └── utils/
│
├── dashboard/
│   └── app.py
│
├── models/
│   └── artifacts/
│
├── tests/
│
├── docs/
│
├── requirements.txt
├── .gitignore
├── README.md
└── capstone_week7_update.md
```

> The exact implementation structure can be adjusted as development progresses.

---

## 12. Reproducibility & Engineering Practices

The project should maintain:

- A reproducible Python environment.
- A documented `requirements.txt`.
- Git-based version control.
- A clear branching strategy.
- Data and model artifact versioning.
- Automated testing/linting where appropriate.
- Documented data lineage.
- Clear assumptions around scenario data.
- A local fallback for the final demonstration.

The DevOps work package specifically includes environment/dependency management, data/model versioning, CI, deployment, and end-to-end integration testing.

---

## 13. Success Criteria

By the end of the project, the team aims to have:

- A validated and reproducible data pipeline.
- A unified facility-equipment dataset.
- Engineered features suitable for modeling.
- A baseline statistical model.
- A trained breakdown-risk model.
- Usage-discrepancy detection logic.
- Documented model evaluation results.
- A working interactive dashboard.
- Clear risk and alert visualization.
- Live model-to-dashboard integration.
- A deployed demonstration environment.
- A tested fallback demonstration option.

---

## 14. Key Project Risks

| Risk | Planned Mitigation |
|---|---|
| KHFC/C-MAPSS data access delays | Begin acquisition early and identify backup public datasets |
| Model underperformance | Maintain the statistical baseline as a fallback |
| Dashboard/model integration delays | Use a mock API early so dashboard development continues |
| Deployment failure near demo day | Freeze deployment changes before presentation and maintain a local fallback |
| Scope creep | Review the MVP scope regularly and maintain focus on the single-equipment-type MVP |

---

## 15. Current Week 7 Status

**Dashboard:** Initial planning/prototyping stage  
**Framework:** Streamlit  
**Visualization:** Plotly / interactive charting  
**Risk view:** UX and visualization structure being established  
**Main challenge:** Presenting equipment risk clearly and actionably without overwhelming healthcare stakeholders  
**Next milestone:** Build the dashboard shell and static risk-view prototype

---

## 16. Project Vision

VitalAsset aims to demonstrate how healthcare equipment data can be transformed into actionable maintenance intelligence.

The long-term workflow is:

> **Collect → Clean → Understand → Predict → Alert → Act**

The system's value is not only in predicting risk, but in making that prediction understandable and actionable for the people responsible for healthcare equipment operations.

---

## Team Vita Analytics

**Project:** VitalAsset  
**Focus:** AI-Based Medical Equipment Utilization & Maintenance Risk Monitoring  
**Phase:** 2 — Weeks 7–12

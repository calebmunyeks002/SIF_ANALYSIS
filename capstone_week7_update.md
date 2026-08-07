# Capstone Week 7 Progress Update — VitalAsset

**Project:** VitalAsset — AI-Based Medical Equipment Utilization & Maintenance Risk Monitoring System  
**Team:** Vita Analytics  
**Phase:** 2 — Week 7  
**Focus:** Dashboard prototyping, risk visualization, and interactive operational visibility

## 1. Capstone Dashboard Progress

Yes. We have started planning and prototyping the dashboard component of the **VitalAsset** capstone project.

VitalAsset is designed to monitor medical equipment utilization and maintenance risk, helping healthcare stakeholders identify equipment that may require attention before breakdowns or operational disruptions occur.

The project plan assigns the Dashboard/Frontend Engineer responsibility for designing the facility/equipment risk view, building the dashboard shell and navigation, developing risk-view components, and eventually integrating live model output. The planned dashboard includes charts, tables, severity indicators, discrepancy flags, and alerts so that risk information can be communicated clearly to hospital administrators and operational stakeholders. fileciteturn2file0L52-L62

During Week 7, the dashboard is being approached as an early prototype rather than a completed production system. The immediate objective is to establish a clear interface and visualization structure that can later consume outputs from the data and ML components.

The project plan specifically identifies **UX wireframes for the risk dashboard** as a Week 7 deliverable. fileciteturn2file0L120-L130

## 2. Dashboard Technology

The planned dashboard technology is **Streamlit**, supported by interactive visualization libraries such as **Plotly**.

The project plan explicitly identifies Streamlit or another lightweight web framework as an appropriate dashboard technology, together with Plotly for charting. fileciteturn2file0L52-L62

Streamlit is useful because it allows the team to move from static notebook-based analysis toward an interactive operational application without requiring a separate frontend technology stack.

The dashboard will evolve through these stages:

1. Establish the dashboard shell and navigation.
2. Build risk-view components using charts, tables, and severity indicators.
3. Develop discrepancy flags and alert components.
4. Initially integrate using mock API/model output.
5. Replace mock integration with live model output.
6. Polish the interface for the final demonstration.

This staged approach prevents dashboard development from being blocked while the ML model is still being finalized. fileciteturn2file0L102-L110

## 3. Capstone Data and Analytical Foundation

The capstone combines healthcare facility and equipment information with maintenance and risk-related data.

The Data Engineering work package identifies acquisition and validation of the **Kenya Health Facility Census (KHFC)** and **C-MAPSS** datasets, development of an incident-grounded scenario dataset, and construction of a unified facility-equipment dataset. fileciteturn2file0L27-L40

Planned features include:

- Equipment usage trends
- Maintenance intervals
- Reporting-discrepancy signals
- Feature selection and validation

These features will provide inputs for the predictive risk component. fileciteturn2file0L89-L96

The ML component is planned to include a baseline statistical model, a breakdown-risk prediction model, and usage-discrepancy detection logic. Model outputs will eventually be consumed by the dashboard. fileciteturn2file0L97-L101

## 4. Week 7 Challenge: Visualizing Equipment Risk Clearly

One major challenge is **presenting equipment risk in a way that is immediately understandable to healthcare decision-makers**.

The dashboard should not simply display raw model predictions. A stakeholder should be able to distinguish between equipment operating normally, equipment showing warning signals, and equipment requiring urgent attention.

This creates a visualization challenge because the dashboard needs to balance:

- Risk severity
- Equipment utilization
- Maintenance status
- Potential breakdown indicators
- Reporting discrepancies
- Facility/equipment context

Too much information could make the dashboard difficult to use, while too little information could make it difficult to understand why an asset has been flagged.

The project plan addresses this by defining charts, tables, severity indicators, discrepancy flags, and alerts as core dashboard components. fileciteturn2file0L52-L62

## 5. Applying Week 7 Learning to VitalAsset

The HSE analytics work from Week 7 provides useful design principles for VitalAsset.

The Safety Command Center exercise emphasizes interactive filtering, clear KPI metrics, time-based trends, categorical breakdowns, risk alerts, data-driven communication, and exportable operational information.

These principles can be transferred to the VitalAsset dashboard. The eventual interface can provide high-level equipment KPIs, allow users to filter facilities or equipment categories, display utilization and maintenance trends, and highlight assets whose predicted breakdown risk exceeds an agreed threshold.

The dashboard should therefore operate as an **operational decision-support interface**, rather than simply being a collection of charts.

## 6. Planned Next Steps

### Week 8
Complete the ingestion pipeline, unified facility-equipment dataset, baseline statistical model, and initial static dashboard mock-up. fileciteturn2file0L131-L143

### Week 9
Complete feature engineering, initial model training, and development of risk-view UI components using placeholder data. fileciteturn2file0L146-L155

### Week 10
Train and tune the breakdown-risk model and discrepancy logic while connecting the dashboard to model output through a mock API and implementing alert/flag components. fileciteturn2file0L158-L168

### Week 11
Complete live model integration, dashboard UI/UX refinement, model evaluation, and deployment to a demonstration environment. fileciteturn2file0L169-L180

### Week 12
Finalize dashboard stability, validate the full pipeline, prepare the final presentation, and maintain a fallback demonstration environment. fileciteturn2file0L181-L188

## 7. Current Status

| Area | Status |
|---|---|
| Dashboard started | Yes — initial planning/prototyping stage |
| Dashboard technology | Streamlit + Plotly |
| Current focus | Risk-dashboard structure and visualization |
| Main Week 7 challenge | Making equipment risk clear and actionable |
| Next milestone | Dashboard shell and static risk-view prototype |

## Conclusion

Week 7 represents an important transition from analytical notebooks to an interactive decision-support application. For VitalAsset, the dashboard will become the primary interface through which equipment utilization, maintenance indicators, discrepancies, and predicted breakdown risks are communicated.

The project plan targets an integrated system in which the data pipeline produces reliable modeling data, the ML component generates defensible risk predictions, and the dashboard communicates those predictions clearly to end users. By developing and testing the interface early, the team can continue dashboard work in parallel with model development.

**Week 7 objective:** establish a clear, interactive dashboard foundation that can later integrate the validated VitalAsset risk model and support a stable live demonstration.

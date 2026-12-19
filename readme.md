# Banking Application Analytics – Data Engineering & BI

## 1. Business Context

This project focuses on analyzing event data generated during the testing of the Baraka Bank mobile application.

The objective is to transform raw application events into meaningful business insights that help decision-makers evaluate application reliability, identify potential issues, and monitor overall application performance.

Using the GIMSI methodology, the project establishes relevant performance indicators and translates technical event data into actionable business information.

## 2. GIMSI Methodology

The project follows the GIMSI methodology to structure the performance management process around three main objectives:

- **O1 – Activity Monitoring:** Monitor application event volume and successful operations.
- **O2 – Problem Identification:** Identify failed events and detect potential application issues.
- **O3 – Performance Analysis:** Analyze event data across relevant dimensions to support decision-making.

## 3. Data Architecture

The project implements an end-to-end data pipeline:

**Elastic Cloud → Databricks → ClickHouse → Power BI**

- **Elastic Cloud:** Source of application event data.
- **Databricks:** Data extraction, transformation, cleaning, and processing using Python and PySpark.
- **ClickHouse:** Analytical data storage and query engine.
- **Power BI:** Interactive dashboards for KPI monitoring and business analysis.

## 4. Data Engineering Pipeline

The pipeline covers the following stages:

1. **Data Extraction:** Retrieve application event data from Elastic Cloud.
2. **Data Transformation:** Process and structure raw events using Databricks.
3. **Data Cleaning:** Handle inconsistencies and prepare reliable analytical data.
4. **Data Loading:** Load the processed data into ClickHouse.
5. **Data Visualization:** Connect Power BI to ClickHouse to build interactive analytical dashboards.

## 5. Key Performance Indicators (KPIs)

The dashboard focuses on several performance indicators:

- **Reliability Rate:** Measure the proportion of successful events.
- **Failed Events:** Monitor unsuccessful application operations.
- **Event Volume:** Track the overall volume of application activity.
- **Success and Failure Distribution:** Analyze the distribution of event statuses.
- **Event Analysis:** Explore application activity across relevant dimensions.

## 6. Dashboard & Visualization

The Power BI dashboard provides an overview of application performance through interactive visualizations.

It helps decision-makers monitor reliability, identify operational issues, and explore application event trends.

### Dashboard Preview

Add your Power BI dashboard screenshots here.

```text
powerbi/
├── dashboard.pbix
└── screenshots/
    ├── overview.png
    ├── reliability.png
    └── event_analysis.png
```

## 7. Technologies & Tools

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | PySpark |
| Data Engineering | Databricks |
| Data Source | Elasticsearch / Elastic Cloud |
| Analytical Database | ClickHouse |
| Business Intelligence | Power BI |
| Methodology | GIMSI |

## 8. Project Objectives

This project demonstrates the implementation of an end-to-end Data Engineering and Business Intelligence solution, combining data pipeline development, analytical storage, KPI design, and business-oriented reporting.

It illustrates how raw application testing data can be transformed into structured information to support performance monitoring and decision-making.
## 9. Project Status & Reproducibility

This project was developed using Elastic Cloud, Databricks, ClickHouse, and Power BI.

The original implementation and data processing workflows were completed during the available cloud trial periods.

The Elastic Cloud and ClickHouse trial environments have since expired. Consequently, the original cloud connections are no longer active.

However, the project documentation, implementation files, architecture, and dashboard screenshots are retained to demonstrate the complete solution and its technical workflow.

# Banking Application Analytics – Data Engineering & Business Intelligence

## 1. Project Overview

An end-to-end Data Engineering and Business Intelligence project focused on analyzing event data generated during the testing of the Baraka Bank mobile application.

The objective is to transform raw application events into structured analytical data and meaningful business insights, enabling decision-makers to monitor application reliability, identify operational issues, and evaluate overall performance.

The project combines the GIMSI performance management methodology with a modern Data Engineering pipeline.

## 2. Business Context & GIMSI Methodology

The project uses application testing events to evaluate application activity, reliability, and performance.

The GIMSI methodology structures the analysis around three main objectives:

- **O1 – Activity Monitoring:** Monitor application event volume and successful operations.
- **O2 – Problem Identification:** Identify failed events and detect potential application issues.
- **O3 – Performance Analysis:** Analyze event data across relevant dimensions to support decision-making.

These objectives guide the selection of KPIs and the design of the Power BI dashboard.

## 3. Data Architecture & Engineering Pipeline

The project implements an end-to-end data pipeline:

**Elastic Cloud → Databricks → ClickHouse → Power BI**

| Component | Role |
|---|---|
| Elastic Cloud | Source of application event data |
| Databricks | Data extraction, cleaning, transformation, and processing using Python and PySpark |
| ClickHouse | Analytical data storage and querying |
| Power BI | Interactive dashboards and KPI visualization |

### Pipeline Workflow

1. **Data Extraction:** Retrieve application events from Elastic Cloud.
2. **Data Transformation:** Process and structure raw events using Databricks.
3. **Data Cleaning:** Handle inconsistencies and prepare reliable analytical data.
4. **Data Loading:** Store processed data in ClickHouse.
5. **Data Visualization:** Connect Power BI to ClickHouse to build interactive dashboards.

## 4. Key Performance Indicators (KPIs)

The dashboard focuses on the following indicators:

- **Reliability Rate:** Measure the proportion of successful events.
- **Failed Events:** Monitor unsuccessful application operations.
- **Total Event Volume:** Track overall application activity.
- **Success vs. Failure Distribution:** Analyze the distribution of event statuses.
- **Event Analysis:** Explore application activity across relevant dimensions.

## 5. Dashboard & Visualization

The Power BI dashboard provides an overview of application performance and reliability through interactive visualizations.

It enables decision-makers to monitor performance indicators, identify operational issues, and explore application event trends.

### Dashboard Preview

Dashboard screenshots are available in the `powerbi/screenshots/` directory.

## 6. Technologies & Tools

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | PySpark |
| Data Engineering | Databricks |
| Data Source | Elasticsearch / Elastic Cloud |
| Analytical Database | ClickHouse |
| Business Intelligence | Power BI |
| Methodology | GIMSI |

## 7. Project Status & Reproducibility

The project was implemented using Elastic Cloud, Databricks, ClickHouse, and Power BI during the available cloud trial periods.

The original Elastic Cloud and ClickHouse trial environments have since expired, and their connections are no longer active.

However, the repository preserves the available implementation files, data samples (where publication is permitted), documentation, architecture, and dashboard visualizations to demonstrate the project's technical workflow and analytical approach.

**Note:** The project analyzes application testing data and does not represent real customer transactions or production banking activity.

## 8. Project Objectives

This project demonstrates the implementation of an end-to-end Data Engineering and Business Intelligence solution, integrating data ingestion, transformation, analytical storage, KPI design, and business-oriented reporting.

It highlights how raw application testing events can be transformed into structured information to support performance monitoring and data-driven decision-making.
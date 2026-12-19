# Business Context – Banking Application Analytics

## 1. Background

Mobile banking applications play an important role in modern banking services. Their reliability and performance directly influence service continuity and user experience.

This project focuses on analyzing event data generated during the testing of the Baraka Bank mobile application.

The available data consists of application testing events collected through Elastic Cloud. These events provide information about application activity and the execution status of different operations.

**Important:** The project analyzes testing data, not real customer transactions or production banking activity.

## 2. Business Problem

Raw application events contain useful technical information, but they are not always directly suitable for business decision-making.

Decision-makers need a clearer overview of application performance to understand:

- How much application activity is being generated?
- What proportion of operations are successful?
- How frequently do failures occur?
- Which event categories or dimensions are associated with problems?
- How does application reliability evolve?

Without structured indicators and appropriate visualizations, identifying operational problems and evaluating performance can be difficult.

## 3. Project Objective

The main objective is to transform raw application testing events into meaningful business information through a structured Data Engineering and Business Intelligence pipeline.

The solution aims to:

- Monitor application activity.
- Measure application reliability.
- Identify failed operations.
- Analyze event distributions.
- Provide decision-makers with interactive performance indicators.

## 4. Business Value

The project provides several potential benefits:

**Performance Monitoring:** Gives decision-makers an overview of application activity and reliability.

**Problem Identification:** Makes unsuccessful operations easier to detect and analyze.

**Decision Support:** Converts technical event data into understandable KPIs.

**Data-Driven Analysis:** Provides a structured foundation for exploring application performance across different dimensions.

## 5. Scope and Limitations

The analysis is based on application testing events.

The results should therefore be interpreted within the context of the testing environment. They do not necessarily represent the actual reliability, availability, or performance of the production banking application.

The project focuses on event analysis, KPI monitoring, data processing, and business intelligence rather than real-time production monitoring.
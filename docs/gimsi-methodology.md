# GIMSI Methodology – Performance Management

## 1. Introduction

The GIMSI methodology is used in this project to structure the performance monitoring process and connect technical data with business objectives.

Instead of simply displaying application logs, the methodology helps identify relevant objectives, define performance indicators, and organize information to support decision-making.

## 2. Performance Objectives

The project is organized around three main objectives.

### O1 – Activity Monitoring

**Objective:** Monitor the overall activity of the banking application during testing.

Relevant indicators:

- Total Event Volume.
- Number of Successful Events.
- Event Status Distribution.

Business question:

How much application activity is generated, and how many operations are successfully executed?

### O2 – Problem Identification

**Objective:** Identify unsuccessful operations and monitor potential application problems.

Relevant indicators:

- Failed Events.
- Failure Rate.
- Failed Events by Category or Dimension.

Business question:

Where are failures occurring, and how significant are they?

### O3 – Performance Analysis

**Objective:** Analyze application event data across relevant dimensions to provide a more detailed understanding of performance.

Relevant indicators:

- Event Distribution.
- Reliability Rate.
- Performance Analysis by Event Type or Other Available Dimensions.

Business question:

What patterns can be identified in application activity and reliability?

## 3. KPI Definitions

### Reliability Rate

Measures the proportion of successful events among all relevant events.

Formula:

Reliability Rate = (Successful Events / Total Events) × 100

### Failed Events

Represents the number of events whose execution status indicates failure.

### Failure Rate

Measures the proportion of failed events among all relevant events.

Formula:

Failure Rate = (Failed Events / Total Events) × 100

### Total Event Volume

Represents the total number of application events recorded during the testing period.

## 4. Performance Monitoring

The defined KPIs are integrated into Power BI dashboards to provide decision-makers with an overview of application activity and reliability.

The dashboard supports:

- Monitoring application event volume.
- Comparing successful and failed operations.
- Evaluating reliability against a defined target.
- Exploring event distributions and potential problem areas.

## 5. Methodological Contribution

The GIMSI approach connects the technical Data Engineering pipeline with business performance management.

It ensures that data extraction, transformation, storage, and visualization serve clearly defined analytical objectives rather than producing technical outputs without business meaning.

The methodology therefore provides the business-oriented foundation of the project.
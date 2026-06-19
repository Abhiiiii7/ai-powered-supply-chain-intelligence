# AI-Powered Supply Chain Intelligence Platform

## Project Overview

This project demonstrates the design and implementation of an end-to-end cloud-based analytics platform for supply chain operations. The solution processes over 180,000 supply-chain transactions, transforms raw operational data into business-ready insights, and leverages Generative AI to automatically generate executive-level recommendations.

The project was built to simulate a real-world enterprise analytics environment where operational data is collected, transformed, analyzed, visualized, and interpreted for decision-makers.

---

# Business Problem

Modern supply chain organizations generate large volumes of operational data but often struggle to convert raw data into actionable intelligence.

Key business challenges include:

* Identifying late delivery risks
* Understanding shipping performance
* Monitoring regional profitability
* Evaluating product category performance
* Providing executive-level operational recommendations

This platform addresses these challenges through cloud-based data engineering, business intelligence, and AI-powered insight generation.

---

# Solution Architecture

DataCo Supply Chain Dataset

↓

Azure Blob Storage

↓

Azure Data Factory

↓

Azure SQL Database

↓

SQL Analytics Views

↓

Power BI Dashboard

↓

Python + OpenAI API

↓

AI-Generated Executive Insights

---

# Technology Stack

## Cloud Services

* Azure Blob Storage
* Azure Data Factory
* Azure SQL Database

## Analytics

* SQL
* Power BI

## AI Layer

* Python
* OpenAI API
* Pandas
* PyODBC

## Development Tools

* Visual Studio Code
* GitHub

---

# Data Engineering Pipeline

## 1. Data Ingestion

The DataCo Supply Chain Dataset was uploaded to Azure Blob Storage where it served as the centralized cloud data source.

### Source

* DataCo Supply Chain Dataset
* 180,519+ operational records

### Destination

* Azure Blob Storage Container

---

## 2. ETL Pipeline

Azure Data Factory was used to automate data movement and transformation.

### Pipeline Flow

CSV File

→ Azure Blob Storage

→ Azure Data Factory Copy Activity

→ Azure SQL Database

### Benefits

* Automated ingestion
* Scalable architecture
* Centralized storage
* Enterprise-grade data movement

---

## 3. Data Warehouse Layer

The cleaned dataset was stored in Azure SQL Database.

### Staging Table

```sql
stg_supply_chain
```

This table acts as the operational data warehouse for reporting and analytics.

---

# SQL Analytics Layer

Several analytical views were created to support business intelligence requirements.

## vw_executive_kpis

Provides high-level executive metrics:

* Total Orders
* Total Revenue
* Total Profit
* Late Delivery Percentage
* Average Shipping Delay

---

## vw_shipping_mode_performance

Analyzes shipping channel performance.

Metrics:

* Total Orders
* Average Profit
* Total Profit
* Late Delivery Percentage

Used to identify operational risks within shipping methods.

---

## vw_region_risk

Analyzes regional performance.

Metrics:

* Total Orders
* Total Profit
* Average Profit
* Late Delivery Percentage

Used to evaluate geographical operational performance.

---

## vw_profitability_analysis

Analyzes profitability by category.

Metrics:

* Revenue
* Profit
* Product Category Performance
* Shipping Mode Performance

Used to identify high-value business segments.

---

# Power BI Dashboard

A multi-page executive dashboard was developed.

---

## Executive Overview

Purpose:

Provide an executive summary of business performance.

Features:

* Revenue KPI
* Profit KPI
* Orders KPI
* Late Delivery KPI
* Profit Contribution by Region
* Shipping Mode Profit Distribution

---

## Shipping Intelligence

Purpose:

Analyze delivery performance across shipping methods.

Features:

* Late Delivery Percentage by Shipping Mode
* Profitability by Shipping Mode
* Shipping Risk Analysis

Key Finding:

First Class shipping exhibited a 95.3% late-delivery rate despite generating the highest average profit per order.

---

## Regional Intelligence

Purpose:

Evaluate geographical performance.

Features:

* Regional Profitability
* Delivery Risk by Region
* Average Profit by Region

Key Finding:

Western Europe and Central America generated the highest overall profits.

---

## Profitability Intelligence

Purpose:

Identify the most profitable business segments.

Features:

* Profit by Product Category
* Revenue by Product Category
* Delivery Risk by Category

Key Finding:

Fishing, Cleats, and Camping & Hiking generated the highest profits.

---

## AI Insights Hub

Purpose:

Generate executive-level recommendations using Generative AI.

Features:

* Executive Summary
* Root Cause Analysis
* Operational Recommendations

Generated automatically using Python and OpenAI API.

---
## Azure Infrastructure

### Azure Blob Storage
Raw supply-chain data was stored in Azure Blob Storage and served as the ingestion layer for the analytics platform.

### Azure Data Factory
Azure Data Factory was used to orchestrate ETL workflows and automate data movement from cloud storage into Azure SQL Database.

### Pipeline Execution
![Pipeline Success](azure_setup/pipeline-success.png)

### Azure SQL Database
Azure SQL Database served as the centralized analytics repository for reporting views and KPI generation.

# AI Integration

A Python application was developed to automate insight generation.

Process:

Azure SQL Views

↓

Python

↓

OpenAI API

↓

AI Insights CSV

↓

Power BI

The AI layer automatically analyzes KPI outputs and generates:

* Executive Summaries
* Root Cause Analysis
* Strategic Recommendations

This eliminates the need for manually writing business reports.

---

# Key Business Findings

## Financial Performance

* Revenue: $36.8M
* Profit: $3.97M
* Orders Processed: 180,519

---

## Operational Performance

* Late Delivery Rate: 54.8%
* First Class Shipping Risk: 95.3%

---

## Regional Performance

Top Profit Regions:

1. Western Europe
2. Central America
3. South America

---

## Product Performance

Top Profit Categories:

1. Fishing
2. Cleats
3. Camping & Hiking

---

# Project Structure

```text
operations_ai_insights

├── powerbi_screenshots
├── BigData_Analysis_Dataset
├── generate_ai_insights.py
├── ai_insights_output.csv
├── README.md
├── .gitignore
└── .env (excluded from GitHub)
```

---

# Future Enhancements

* Azure OpenAI Integration
* Real-Time Data Streaming
* Power BI Service Deployment
* Automated Daily Insight Generation
* Predictive Delivery Risk Models
* Supply Chain Forecasting Models

---

# Author

Abhinav Varma Konderu

MS Business Analytics

California State University, Northridge

---

# Skills Demonstrated

* Data Engineering
* Cloud Analytics
* Azure Data Factory
* Azure SQL Database
* SQL Development
* Power BI
* Business Intelligence
* Generative AI
* Python Automation
* Executive Reporting

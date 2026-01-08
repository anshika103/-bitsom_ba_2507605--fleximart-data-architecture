# FlexiMart Data Architecture Project

**Student Name:** Anshika Ranjan
**Student ID:** bitsom_ba_2507605
**Email:** anshikaranjan103@gmail.com
**Date:** January 8, 2026

## Project Overview
This project involved building a robust data architecture for FlexiMart, featuring an automated ETL pipeline, a NoSQL catalog for flexible product management, and a Star Schema Data Warehouse for advanced OLAP business intelligence.

## Repository Structure
├── part1-database-etl/
├── part2-nosql/
├── part3-datawarehouse/
│   ├── star_schema_design.md
│   ├── warehouse_schema.sql
│   ├── warehouse_data.sql
│   └── analytics_queries.sql
├── .gitignore
└── README.md

## Key Learnings
I successfully implemented a data warehouse with a 100% data match across 40 transactions. I also learned how to use window functions to identify that the 'MacBook Pro' accounts for 34.52% of total company revenue.

## Challenges Faced
1. **Duplicate Keys:** Resolved `dim_date` primary key conflicts by implementing a `TRUNCATE` script during data loading.
2. **PostgreSQL Compatibility:** Adapted the schema to use `SERIAL` types to handle auto-incrementing keys correctly in pgAdmin.
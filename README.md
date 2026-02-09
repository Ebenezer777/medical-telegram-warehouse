# Medical Telegram Warehouse: End-to-End Data Pipeline

## Overview
This project extracts medical data from Ethiopian Telegram channels, processes it using dbt, enriches it with YOLOv8 object detection, and serves insights via FastAPI.

## Architecture
1. **Extract**: Telethon scraper collects messages/images into a local Data Lake.
2. **Load**: Python script loads JSON to PostgreSQL `raw` schema.
3. **Transform**: dbt builds a Star Schema (Staging -> Marts).
4. **Enrich**: YOLOv8 detects objects in images (categorizing as 'promotional' vs 'product').
5. **Serve**: FastAPI endpoints for analytical queries.
6. **Orchestrate**: Dagster manages dependencies and scheduling.

## Setup
1. Clone repo.
2. `pip install -r requirements.txt`
3. Configure `.env` with Telegram API credentials.
4. Run orchestration: `dagster dev -f scripts/pipeline.py`.

## Data Model
- **Fact Table**: `fct_messages` (links views, forwards, and text analysis).
- **Dimension Tables**: `dim_channels`, `dim_dates`.
- **Enrichment Table**: `fct_image_detections` (YOLO outputs).
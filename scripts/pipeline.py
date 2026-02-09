from dagster import asset, job, Definitions
import subprocess

@asset
def telegram_data():
    subprocess.run(["python", "src/scraper.py"], check=True)

@asset(deps=[telegram_data])
def raw_to_postgres():
    subprocess.run(["python", "src/database_loader.py"], check=True)

@asset(deps=[raw_to_postgres])
def dbt_transform():
    subprocess.run(["dbt", "run", "--project-dir", "medical_warehouse"], check=True)

@asset(deps=[dbt_transform])
def yolo_enrichment():
    subprocess.run(["python", "src/yolo_detect.py"], check=True)

defs = Definitions(assets=[telegram_data, raw_to_postgres, dbt_transform, yolo_enrichment])
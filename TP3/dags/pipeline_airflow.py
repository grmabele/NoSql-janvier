from airflow import DAG
from airflow.operators.python_operator import PythonOperator
from datetime import datetime, timedelta
import sys
sys.path.append("/usr/local/airflow/scripts")  
from collect_api import fetch_cities, insert_city

def pipeline():
    cities = fetch_cities("Paris")
    for city in cities:
        insert_city(city)

default_args = {
    "owner": "user",
    "depends_on_past": False,
    "start_date": datetime(2026, 1, 15),
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

dag = DAG(
    "pipeline_api_mongo",
    default_args=default_args,
    schedule_interval="@daily",  # ou "0 6 * * *"
    catchup=False,
)

task = PythonOperator(
    task_id="collect_and_insert",
    python_callable=pipeline,
    dag=dag
)

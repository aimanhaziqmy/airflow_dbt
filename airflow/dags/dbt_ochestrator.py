import sys
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
# from docker.types import Mount

sys.path.append('/opt/airflow/nssp/app')
sys.path.append('/opt/airflow/api-request')
from main import main as nssp_main
from insert_records import read_yaml_config, read_csv_data, pushing_data_to_db

default_args = {
    'description':'A DAG to ochestrate data',
    'start_date':datetime(2025, 4, 30),
    'catchup':False,
}

dag = DAG(
    dag_id='live-cardiology-dbt-ochestrator',
    default_args=default_args,
    schedule=timedelta(minutes=15)
)

with dag:
    task1 = PythonOperator(
        task_id='read_yaml_config',
        python_callable=read_yaml_config
    )

    task2 = PythonOperator(
        task_id='read_csv_data',
        python_callable=read_csv_data
    )

    task3 = PythonOperator(
        task_id='nssp_main_processing',
        python_callable=nssp_main
    )

    task4 = PythonOperator(
        task_id='pushing_data_to_db',
        python_callable=pushing_data_to_db
    )

    task1 >> task2 >> task3 >> task4

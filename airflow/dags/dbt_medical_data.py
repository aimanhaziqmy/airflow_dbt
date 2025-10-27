import sys
from airflow import DAG
from airflow.operators.python import PythonOperator
# from airflow.providers.docker.operators.docker import DockerOperator
from datetime import datetime, timedelta
# from docker.types import Mount
sys.path.append('/opt/airflow/api-request')
from helper_functions import load_data, load_yaml, consolidate_fragemented_rows, expand_nested_data, clean_and_normalised_data, auto_label, extract_data

default_args = {
    'description':'A DAG to ochestrate data',
    'start_date':datetime(2025, 4, 30),
    'catchup':False,
}

dag = DAG(
    dag_id='staging_semi_structured_data_pipeline',
    default_args=default_args,
    schedule=timedelta(minutes=20)
)

with dag:
    task1 = PythonOperator(
        task_id='extract_csv_data',
        python_callable=extract_data
    )
    task2 = PythonOperator(
        task_id='load_yaml_config',
        python_callable=load_yaml
    )
    task3 = PythonOperator(
        task_id='consolidate_fragemented_rows',
        python_callable=consolidate_fragemented_rows
    )
    task4 = PythonOperator(
        task_id='expand_nested_data',
        python_callable=expand_nested_data
    )
    task5 = PythonOperator(
        task_id='clean_and_normalised_data',
        python_callable=clean_and_normalised_data
    )
    task6 = PythonOperator(
        task_id='auto_labeller',
        python_callable=auto_label
    )
    task7 = PythonOperator(
        task_id='load_data_to_postgres_database',
        python_callable=load_data
    )


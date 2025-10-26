import sys
from airflow import DAG
from airflow.operators.python import PythonOperator
# from airflow.providers.docker.operators.docker import DockerOperator
from datetime import datetime, timedelta
# from docker.types import Mount

def testingfx():
    print("Hello there")


default_args = {
    'description':'A DAG to ochestrate data',
    'start_date':datetime(2025, 4, 30),
    'catchup':False,
}

dag = DAG(
    dag_id='rehab_patient_data',
    default_args=default_args,
    schedule=timedelta(minutes=5)
)

with dag:
    task3 = PythonOperator(
        task_id='ingest_data_task_test',
        python_callable=testingfx
    )
    # task2 = DockerOperator(
    #   task_id='transform_data_task',
    #   image='ghcr.io/dbt-labs/dbt-postgres:1.9.latest',
    #   command='run --full-refresh',
    #   working_dir='/usr/app',
    #   mounts=[
    #     Mount(source='/home/aiman/airflow_dbt/weather-data-project/dbt/my_project',
    #         target='/usr/app',
    #         type='bind'),
    #     Mount(source='/home/aiman/airflow_dbt/weather-data-project/dbt/profiles.yml',
    #         target='/root/.dbt/profiles.yml',
    #         type='bind'),
    #   ],
    #   network_mode='weather-data-project_airflow_network',
    #   docker_url='unix://var/run/docker.sock',
    #   auto_remove='success'
    # )

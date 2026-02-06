""""
Simple Program to demonstrate TaskFlow API in Airflow
"""

from airflow import DAG
from airflow.decorators import task,dag
from pendulum import datetime
from airflow.operators.python import PythonOperator

default_args = {
    'owner': 'airflow',
    'start_date': datetime(2026, 1, 1),
    'retries': 1,
    'retry_delay': 300,
}


def _task_a():
    print("Task A completed")

def _task_B():
    print("Task B completed")


with DAG(dag_id='dag_usage_method_b',
        default_args=default_args,
        schedule='@daily',
        tags=['example','setup'],
        catchup=False) as dag:

    task_a = PythonOperator(
        task_id='task_a',
        python_callable=_task_a
    )

    task_b = PythonOperator(
        task_id='task_b',
        python_callable=_task_B
    )
    task_a >> task_b


    
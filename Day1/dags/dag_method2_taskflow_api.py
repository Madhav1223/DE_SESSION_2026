"""
Method 2: Creating DAG using TaskFlow API (@dag decorator)
This is the modern, Pythonic way introduced in Airflow 2.0.
"""

from datetime import datetime, timedelta
from airflow.decorators import dag, task
from airflow.operators.bash import BashOperator

# Default arguments
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# Create DAG using @dag decorator
@dag(
    dag_id='method2_taskflow_api_dag',
    default_args=default_args,
    description='DAG created using TaskFlow API with @dag decorator',
    schedule='@daily',
    start_date=datetime(2026, 2, 1),
    catchup=False,
    tags=['example', 'method2', 'taskflow_api'],
)
def my_taskflow_dag():
    """
    TaskFlow API DAG using decorators
    """
    
    # Task 1: Python task using @task decorator
    @task()
    def extract_data():
        print("Extracting data using TaskFlow API...")
        data = {'value': 42, 'name': 'TaskFlow'}
        return data
    
    # Task 2: Python task that receives output from previous task
    @task()
    def transform_data(data: dict):
        print(f"Transforming data: {data}")
        data['transformed'] = True
        data['value'] = data['value'] * 2
        print("Method 2: TaskFlow API approach completed!")
        return data
    
    # Define task dependencies (automatic with data passing)
    extracted = extract_data()
    transformed = transform_data(extracted)


    # extracted >> transformed

# Instantiate the DAG
dag_instance = my_taskflow_dag()

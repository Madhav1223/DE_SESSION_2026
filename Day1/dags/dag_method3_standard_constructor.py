"""
Method 3: Creating DAG using Standard Constructor
This is the traditional way before context managers were introduced.
Tasks are explicitly assigned to the DAG.
"""

from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator

# Default arguments
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# Python callable function
def process_data():
    print("Processing data using Method 3 - Standard Constructor!")
    return "Data processed"

# Create DAG using standard constructor (no context manager)
dag = DAG(
    dag_id='method3_standard_constructor_dag',
    default_args=default_args,
    description='DAG created using standard constructor without context manager',
    schedule='@daily',
    start_date=datetime(2026, 2, 1),
    catchup=False,
    tags=['example', 'method3', 'constructor'],
)

# Create tasks and explicitly assign them to the DAG
# Notice the 'dag=dag' parameter in each operator

task1 = BashOperator(
    task_id='start_task',
    bash_command='echo "Starting DAG using standard constructor method"',
    dag=dag,  # Explicitly assign DAG
)

task2 = PythonOperator(
    task_id='process_data',
    python_callable=process_data,
    dag=dag,  # Explicitly assign DAG
)

task3 = BashOperator(
    task_id='end_task',
    bash_command='echo "Method 3: Standard Constructor approach completed!"',
    dag=dag,  # Explicitly assign DAG
)

# Set task dependencies
task1 >> task2 >> task3

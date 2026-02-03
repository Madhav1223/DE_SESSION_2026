"""
Method 1: Creating DAG using Context Manager (with statement)
This is the most common and recommended approach.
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
def print_hello():
    print("Hello from Method 1 - Context Manager!")
    return "Task completed successfully"

# Create DAG using context manager
with DAG(
    dag_id='method1_context_manager_dag',
    default_args=default_args,
    description='DAG created using context manager (with statement)',
    schedule='@daily',
    start_date=datetime(2026, 2, 1),
    catchup=False,
    tags=['example', 'method1', 'context_manager'],
) as dag:
    
    # Task 1: Bash operator
    task1 = BashOperator(
        task_id='print_date',
        bash_command='date',
    )
    
    # Task 2: Python operator
    task2 = PythonOperator(
        task_id='print_hello',
        python_callable=print_hello,
    )
    
    # Set task dependencies
    task1 >> task2

""""
Simple Program to demonstrate TaskFlow API in Airflow
"""

from airflow import DAG
from airflow.decorators import task,dag
from pendulum import datetime
from airflow.providers.standard.operators.python import PythonOperator, BranchPythonOperator
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator
from airflow.providers.standard.operators.bash import BashOperator
from airflow.operators.empty import EmptyOperator
from airflow.utils.trigger_rule import TriggerRule
from airflow.models import Variable
default_args = {
    'owner': 'airflow',
    'start_date': datetime(2026, 1, 1),
    'retries': 1,
    'retry_delay': 300,
    'email': ['hi@example.com'],
    'email_on_failure': True,
    'email_on_retry': True,
}


def _task_a():
    print("Task A completed")

def _task_B():
    print("Task B completed")

def _branch_logic():
    """Choose between bash and sql tasks based on Airflow Variable"""
    task_choice = Variable.get('task_choice', default_var='sql')
    
    if task_choice == 'bash':
        return 'bash_task'
    else:
        return 'sql_task'


with DAG(dag_id='dag_usage_method_b',
        default_args=default_args,
        schedule='@daily',
        tags=['example','setup'],
        catchup=False) as dag:

    start_task = EmptyOperator(
        task_id='start_task'
    )

    task_a = PythonOperator(
        task_id='task_a',
        python_callable=_task_a
    )

    task_b = PythonOperator(
        task_id='task_b',
        python_callable=_task_B
    )

    branch_task = BranchPythonOperator(
        task_id='branch_task',
        python_callable=_branch_logic
    )

    bash_task = BashOperator(
        task_id='bash_task',
        bash_command='echo "Bash branch selected!"'
    )

    sql_task = SQLExecuteQueryOperator(
        task_id='sql_task',
        conn_id='my_postgres_conn',
        sql="""
        SELECT current_database(  as database, 
               current_schema() as schema,
               current_user as user;
        """
    )

    join_task = EmptyOperator(
        task_id='join_task',
        trigger_rule=TriggerRule.NONE_FAILED_MIN_ONE_SUCCESS
    )

    dummy_task = EmptyOperator(
        task_id='dummy_task'
    )

    end_task = EmptyOperator(
        task_id='end_task'
    )

    start_task >> task_a >> task_b >> branch_task >> [bash_task, sql_task] >> join_task >> dummy_task >> end_task


    
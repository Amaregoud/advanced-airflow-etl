
from datetime import datetime, timezone

from airflow.sdk import dag, task


@dag(
    dag_id="first_airflow_dag",
    start_date=datetime(2026, 12, 11, tzinfo=timezone.utc),
    schedule=None,
    catchup=False
)
def first_airflow_dag():

    @task
    def say_hello():
        print("Hello from Airflow!")

    @task
    def say_welcome():
        print("Welcome to Data Engineering!")

    say_hello() >> say_welcome()


first_airflow_dag()

# Airflow Twitter ETL Pipeline

This project demonstrates a simple ETL (Extract, Transform, Load) pipeline using Apache Airflow to collect data from Twitter using the Tweepy library. The pipeline is designed to automate the process of fetching tweets, processing them, and preparing them for further analysis or storage.

## Features
- **Automated Data Collection:** Uses Airflow DAGs to schedule and manage the ETL workflow.
- **Twitter API Integration:** Utilizes Tweepy to connect to the Twitter API and extract tweet data.
- **ETL Process:** Includes extraction, transformation, and loading steps, all orchestrated by Airflow.

## Project Structure
- `twitter_dag.py`: Defines the Airflow DAG and tasks for the ETL pipeline.
- `twitter_etl.py`: Contains the ETL logic, including functions for extracting, transforming, and loading Twitter data.

## Setup Instructions
1. **Clone the Repository:**
   ```bash
   git clone https://github.com/<your-username>/airflow-twitter-etl.git
   cd airflow-twitter-etl
   ```
2. **Install Dependencies:**
   Ensure you have Python and Airflow installed. You will also need Tweepy:
   ```bash
   pip install apache-airflow tweepy
   ```
3. **Configure Twitter API Credentials:**
   Update your Twitter API keys in the appropriate section of `twitter_etl.py`.
4. **Run Airflow:**
   Initialize and start the Airflow scheduler and webserver to trigger the DAG.

## What Has Been Done
- Set up an Airflow DAG to automate the ETL process for Twitter data.
- Implemented ETL logic using Tweepy for data extraction.
- Provided clear project structure and documentation for easy setup and understanding.

## License
This project is public and open-source. Feel free to use and modify it for your own purposes.

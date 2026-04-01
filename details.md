One-Line Checklist (End-to-End)
	•	Install Python, Java, PySpark, and set up VS Code - ✅
	•	Create project folder with data (raw/bronze/silver/gold) and state directories - ✅
	•	Create realistic transaction CSV data with duplicates, failures, timestamps - ✅
	•	Initialize SparkSession in pipeline.py - ✅
	•	Read raw CSV data from data/raw/ - ✅
	•	Write raw data to Parquet in data/bronze/ - ✅
	•	Create and initialize state/last_run.txt with default timestamp
	•	Read last processed timestamp from state file
	•	Load bronze Parquet data into DataFrame
	•	Filter only new records using timestamp > last_processed_time
	•	Handle edge case where no new data is present
	•	Remove duplicate transactions using transaction_id
	•	Clean data (handle nulls, invalid rows, filter valid transactions)
	•	Add derived columns like transaction_hour and high_value_flag
	•	Write cleaned data to data/silver/ in append mode
	•	Compute business metrics (TPV, active users, failure rate, category spend)
	•	Write aggregated results to data/gold/
	•	Extract max timestamp from processed data
	•	Update last_run.txt with latest timestamp
	•	Apply partitioning (e.g., by category) while writing Parquet
	•	Run .explain() to analyze execution plan
	•	Add new raw data file and rerun pipeline to test incremental behavior
	•	Verify only new data is processed (no reprocessing)
	•	Run entire pipeline using python pipeline.py
	•	Write a strong README with architecture, logic, and insights
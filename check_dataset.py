from google.cloud import bigquery

# Create client
client = bigquery.Client()

# Dataset reference
dataset_id = "bigquery-public-data.stackoverflow"

# Get dataset (optional, just to confirm it exists)
dataset = client.get_dataset(dataset_id)
print(f"Dataset loaded: {dataset.dataset_id}\n")

# List tables
tables = client.list_tables(dataset_id)

print("Tables inside dataset:\n")

for table in tables:
    print(table.table_id)

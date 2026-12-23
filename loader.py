from datetime import datetime, timezone
from google.cloud import bigquery

FILE_PATH = "2026NYN.EVN"
TABLE_ID = "retrosheets-baseball-518120.bronze.retrosheet_event_lines"

# quick test
client = bigquery.Client(project="retrosheets-baseball-518120")
print([d.dataset_id for d in client.list_datasets()])

# TODO 1: set loaded_at ONCE, as a UTC timestamp string (hint: .isoformat())


loaded_at = ...

rows = []
# encoding="utf-8-sig" drops a byte-order mark if there is one
with open(FILE_PATH, encoding="utf-8-sig") as f:
    for line_number, line in enumerate(f, start=1):
        # TODO 2: strip the line ending (both \r and \n)
        # TODO 3: append a dict with all four columns
        ...


client = bigquery.Client()
job_config = bigquery.LoadJobConfig(
    # TODO 4: should this append or overwrite? Which WriteDisposition?


)
job = client.load_table_from_json(rows, TABLE_ID, job_config=job_config)
job.result()
print(f"Loaded {len(rows)} lines")
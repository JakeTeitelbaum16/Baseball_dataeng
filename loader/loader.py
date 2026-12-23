from datetime import datetime, timezone
from google.cloud import bigquery
from pathlib import Path

FILE_PATH = Path("/Users/jaketeitelbaum/CS/2027/Baseball_dataeng-1/Raw_Data/2026eve/2026NYN.EVN")
TABLE_ID = "retrosheets-baseball-518120.bronze.retrosheet_event_lines"


loaded_at = datetime.now(timezone.utc).isoformat()

rows = []
# encoding="utf-8-sig" drops a byte-order mark if there is one
with open(FILE_PATH, encoding="utf-8-sig") as f:
    for line_number, line in enumerate(f, start=1):
        line = line.rstrip("\r\n")
        
        row = {
            "source_file": FILE_PATH.name,
            "line_number": line_number,
            "raw_line": line,
            "loaded_at": loaded_at
        }
        rows.append(row)


client = bigquery.Client()
job_config = bigquery.LoadJobConfig(
    # TODO 4: should this append or overwrite? Which WriteDisposition?
    write_disposition = bigquery.WriteDisposition.WRITE_APPEND


)
job = client.load_table_from_json(rows, TABLE_ID, job_config=job_config)
job.result()
print(f"Loaded {len(rows)} lines")
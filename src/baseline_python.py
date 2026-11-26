import json
from pathlib import Path
import csv

## JSON transaction location
trans_file = Path(r"~/Projects/DE_capstone/data/sample/baseline_transactions.json").expanduser()

## Creating csv
csv_create = Path("baseline_transactions_clean.csv")
csv_create.touch()

# Moving csv
destination = Path(r"~/Projects/DE_capstone/data/sample/").expanduser()
csv_file = csv_create.move_into(destination,)

## Processing JSON transactions
with trans_file.open("r", encoding="utf-8") as file:
    data = json.load(file)

processed_transactions = []

for transactions in data:
    if transactions["amount"] != "invalid":
        transactions["amount"] = (float(transactions["amount"]))
        transactions["transaction_type"] = str.upper(transactions["transaction_type"])
        processed_transactions.append(transactions)
    else:
        print("Invalid Transcation Found!:", transactions["transaction_id"],transactions["amount"])

## Creating csv formatt
with Path.open(csv_file, "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["transaction_id","account_id","transaction_type","amount"])
    writer.writeheader()
    writer.writerows(processed_transactions)

print("Procesess complete")
print(f"csv lives here: {csv_file}")

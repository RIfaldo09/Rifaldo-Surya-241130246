import csv
import json
from kafka import KafkaProducer

CSV_PATH = "DataCoSupplyChainDataset.csv"
TOPIC_NAME = "dataco.shipments.raw"

producer = KafkaProducer(
    bootstrap_servers=["localhost:9092"],
    key_serializer=lambda k: str(k).encode("utf-8"),
    value_serializer=lambda v: json.dumps(v, ensure_ascii=False).encode("utf-8"),
)

sent = 0
with open(CSV_PATH, mode="r", encoding="latin1", newline="") as f:
    for row in csv.DictReader(f):
        key = row.get("Order Id") or row.get("Customer Id") or ""
        producer.send(TOPIC_NAME, key=key, value=row)
        sent += 1
        if sent % 25000 == 0:
            producer.flush()
            print(f"Progress terkirim: {sent} event")

producer.flush()
producer.close()
print(f"Selesai. Total event terkirim: {sent}")
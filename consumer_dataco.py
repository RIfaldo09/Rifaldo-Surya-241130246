import json
from pathlib import Path
from kafka import KafkaConsumer

TOPIC_NAME = "dataco.shipments.raw"
OUT_PATH = Path("staging/dataco_shipments_raw.jsonl")
OUT_PATH.parent.mkdir(parents=True, exist_ok=True)

consumer = KafkaConsumer(
    TOPIC_NAME,
    bootstrap_servers=["localhost:9092"],
    group_id="dataco-landing-group",
    auto_offset_reset="earliest",
    enable_auto_commit=True,
    consumer_timeout_ms=10000,
    key_deserializer=lambda k: k.decode("utf-8") if k else "",
    value_deserializer=lambda v: json.loads(v.decode("utf-8")),
)

count = 0
with open(OUT_PATH, mode="w", encoding="utf-8") as out:
    for msg in consumer:
        record = {
            "partition": msg.partition,
            "offset": msg.offset,
            "key": msg.key,
            "payload": msg.value,
        }
        out.write(json.dumps(record, ensure_ascii=False) + "\n")
        count += 1
        if count % 25000 == 0:
            print(f"Progress tersimpan: {count} event")

consumer.close()
print(f"Selesai. Total event tersimpan di {OUT_PATH}: {count}")
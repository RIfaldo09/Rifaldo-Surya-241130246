# Rifaldo-Surya-241130246

Repositori implementasi _end-to-end data pipeline_ Project UAS mata kuliah **TIBDTM.202 Teknologi dan Manajemen Big Data** (Universitas Mikroskil, Kelas BDA A).

## Dataset

- Sumber: `DataCoSupplyChainDataset.csv` (180.519 baris, 53 kolom) dan `DescriptionDataCoSupplyChain.csv` (52 deskripsi field).
- Target Data Warehouse: Databricks Unity Catalog (`workspace.rifaldo_241130246_dw`), format Delta Lake (`fact_shipments`, `dim_customer`).

## Struktur Repositori

- `docker-compose.yml`: konfigurasi broker Apache Kafka (KRaft mode).
- `notebooks/03_analytics_queries.sql`: kueri analitik untuk verifikasi hasil di Data Warehouse.

## Cara Menjalankan Kafka

1. Jalankan broker:
   ```bash
   docker compose up -d
   ```

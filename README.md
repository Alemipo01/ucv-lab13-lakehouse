# Laboratorio 12 - Glue Jobs Local, PySpark e Iceberg

Pipeline local: DummyJSON API -> S3 Bronze -> Iceberg Silver -> Iceberg Gold.

## Inicio

```powershell
docker compose up -d
cd terraform
terraform init
terraform apply -auto-approve
cd ..
python -m pip install -r requirements.txt
python pipelines/products/bootstrap_catalog.py
python pipelines/products/ingest/ingest_products.py
```

Los jobs Spark se ejecutan dentro del contenedor `glue5`.


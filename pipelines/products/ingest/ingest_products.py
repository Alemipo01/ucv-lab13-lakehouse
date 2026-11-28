"""Extrae productos de DummyJSON y los deja en la capa Bronze de S3 local."""
import json
import os
from datetime import datetime, timezone

import boto3
import requests

ENDPOINT = os.getenv("AWS_ENDPOINT_URL", "http://localhost:4566")
BUCKET = os.getenv("BRONZE_BUCKET", "ucv-bigdata-products")

response = requests.get("https://dummyjson.com/products?limit=100", timeout=30)
response.raise_for_status()
products = response.json()["products"]

run_dt = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H-%M-%SZ")
key = f"products/bronze/run_dt={run_dt}/products.json"

s3 = boto3.client(
    "s3",
    endpoint_url=ENDPOINT,
    region_name="us-east-1",
    aws_access_key_id="test",
    aws_secret_access_key="test",
)
s3.put_object(
    Bucket=BUCKET,
    Key=key,
    Body=json.dumps(products, ensure_ascii=False).encode("utf-8"),
    ContentType="application/json",
)
print(f"HTTP {response.status_code}")
print(f"Productos enviados: {len(products)}")
print(f"s3://{BUCKET}/{key}")


"""Validaciones finales de las capas Silver y Gold de Iceberg."""
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

BUCKET = "ucv-bigdata-products"
CATALOG = "local"
DATABASE = "products_db"

spark = (
    SparkSession.builder
    .appName("verify-iceberg-tables")
    .config(f"spark.sql.catalog.{CATALOG}", "org.apache.iceberg.spark.SparkCatalog")
    .config(f"spark.sql.catalog.{CATALOG}.catalog-impl", "org.apache.iceberg.aws.glue.GlueCatalog")
    .config(f"spark.sql.catalog.{CATALOG}.io-impl", "org.apache.iceberg.aws.s3.S3FileIO")
    .config(f"spark.sql.catalog.{CATALOG}.warehouse", f"s3://{BUCKET}/warehouse")
    .config(f"spark.sql.catalog.{CATALOG}.client.region", "us-east-1")
    .config(f"spark.sql.catalog.{CATALOG}.glue.endpoint", "http://floci:4566")
    .config(f"spark.sql.catalog.{CATALOG}.s3.endpoint", "http://floci:4566")
    .config(f"spark.sql.catalog.{CATALOG}.s3.path-style-access", "true")
    .config("spark.hadoop.fs.s3a.endpoint", "http://floci:4566")
    .config("spark.hadoop.fs.s3a.path.style.access", "true")
    .config("spark.hadoop.fs.s3a.access.key", "test")
    .config("spark.hadoop.fs.s3a.secret.key", "test")
    .getOrCreate()
)

silver = spark.table(f"{CATALOG}.{DATABASE}.products_silver")
gold = spark.table(f"{CATALOG}.{DATABASE}.product_category_summary")

print("=== VALIDACIÓN SILVER ===")
print(f"Filas Silver: {silver.count()}")
duplicates = silver.groupBy("id").count().filter(col("count") > 1).count()
print(f"IDs duplicados: {duplicates}")
silver.orderBy("id").show(10, truncate=False)

print("=== VALIDACIÓN GOLD ===")
print(f"Categorías Gold: {gold.count()}")
gold.orderBy("category").show(50, truncate=False)


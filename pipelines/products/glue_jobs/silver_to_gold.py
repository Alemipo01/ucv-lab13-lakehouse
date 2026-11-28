"""Tabla Iceberg Silver -> resumen Iceberg Gold por categoría."""
from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, count, round

BUCKET = "ucv-bigdata-products"
CATALOG = "local"
DATABASE = "products_db"

spark = (
    SparkSession.builder
    .appName("silver-to-gold")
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
gold = silver.groupBy("category").agg(
    count("*").alias("product_count"),
    round(avg("price"), 2).alias("avg_price"),
    round(avg("stock"), 2).alias("avg_stock"),
)

gold.writeTo(f"{CATALOG}.{DATABASE}.product_category_summary").using("iceberg").createOrReplace()
print("Gold creada correctamente")


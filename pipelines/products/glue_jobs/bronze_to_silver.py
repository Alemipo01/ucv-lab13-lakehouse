"""Bronze JSON -> tabla Iceberg Silver, eliminando duplicados por id."""
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, current_timestamp

BUCKET = "ucv-bigdata-products"
CATALOG = "local"
DATABASE = "products_db"

spark = (
    SparkSession.builder
    .appName("bronze-to-silver")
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

source = f"s3a://{BUCKET}/products/bronze/*/products.json"
bronze = spark.read.option("multiline", "true").json(source)

silver = (
    bronze.dropDuplicates(["id"])
    .select(
        col("id").cast("long"), col("title"), col("category"),
        col("price").cast("double"), col("stock").cast("int"),
        current_timestamp().alias("processed_at"),
    )
)

spark.sql(f"CREATE NAMESPACE IF NOT EXISTS {CATALOG}.{DATABASE}")
silver.writeTo(f"{CATALOG}.{DATABASE}.products_silver").using("iceberg").createOrReplace()
print("Silver creada correctamente")


"""Crea la base de datos Glue en el emulador local.

Se mantiene separada de Terraform por una incompatibilidad del identificador que
devuelve Floci con la versión actual del proveedor AWS.
"""
import boto3
from botocore.exceptions import ClientError

glue = boto3.client(
    "glue",
    endpoint_url="http://localhost:4566",
    region_name="us-east-1",
    aws_access_key_id="test",
    aws_secret_access_key="test",
)

try:
    glue.create_database(DatabaseInput={"Name": "products_db"})
    print("Base de datos Glue creada: products_db")
except ClientError as error:
    if error.response["Error"]["Code"] in {"AlreadyExistsException", "AlreadyExists"}:
        print("La base de datos Glue ya existe: products_db")
    else:
        raise

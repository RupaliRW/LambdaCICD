import json
import requests
import boto3
import os
from datetime import datetime


def lambda_handler(event, context):
    url = "https://jsonplaceholder.typicode.com/users"

    response = requests.get(url)
    response.raise_for_status()
    data = response.json()

    s3 = boto3.client("s3")
    filename = "mypro_raw_" + datetime.now().strftime("%Y%m%dT%H%M%S") + ".json"

    bucket = os.environ.get("TARGET_BUCKET", "bdtraining250226")
    s3.put_object(
        Bucket=bucket,
        Key="bronze/toprocess/" + filename,
        Body=json.dumps(data).encode("utf-8"),
    )

    return {
        "statusCode": 200,
        "body": json.dumps("ingestion completed")
    }

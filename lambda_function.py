import json
import urllib.request
import boto3
import os
from datetime import datetime


def lambda_handler(event, context):
    url = "https://jsonplaceholder.typicode.com/users"

    with urllib.request.urlopen(url) as response:
        data = json.loads(response.read().decode("utf-8"))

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

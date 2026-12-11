def lambda_handler(event, context):

    for record in event.get("Records", []):
        bucket = record["s3"]["bucket"]["name"]
        object_key = record["s3"]["object"]["key"]

        message = (
            "New file uploaded successfully!\n"
            f"Bucket: {bucket}\n"
            f"File: {object_key}"
        )

        print(message)

    return {
        "statusCode": 200,
        "body": "Notification processed successfully"
    }

from flask import Flask, request, render_template
import boto3
import os

app = Flask(__name__)

S3_BUCKET = os.environ.get("S3_BUCKET")
AWS_REGION = os.environ.get("AWS_REGION", "us-east-1")

s3 = boto3.client("s3", region_name=AWS_REGION)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_file():
    if "file" not in request.files:
        return "No file selected", 400

    file = request.files["file"]

    if file.filename == "":
        return "Please select a file", 400

    try:
        s3.upload_fileobj(file, S3_BUCKET, file.filename)
        return f"File {file.filename} uploaded successfully!"
    except Exception as error:
        app.logger.exception("Upload failed")
        return "File upload failed", 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

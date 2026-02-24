import json
import os
import time
import boto3

transcribe = boto3.client("transcribe")

S3_BUCKET = os.environ["S3_BUCKET"]
OUTPUT_PREFIX = os.environ["OUTPUT_PREFIX"]


def lambda_handler(event, context):
    try:
        record = event["Records"][0]
        bucket_name = record["s3"]["bucket"]["name"]
        object_key = record["s3"]["object"]["key"]

        job_name = f"{object_key.replace('/', '_').replace('.', '_')}_{int(time.time())}"
        media_uri = f"s3://{bucket_name}/{object_key}"

        print(f"Starting transcription job for: {media_uri}")
        print(f"Job Name: {job_name}")

        transcribe.start_transcription_job(
            TranscriptionJobName=job_name,
            Media={"MediaFileUri": media_uri},
            MediaFormat="m4a",
            LanguageCode="en-US",
            OutputBucketName=S3_BUCKET,
            OutputKey=OUTPUT_PREFIX,
        )

        return {
            "statusCode": 200,
            "body": json.dumps({
                "message": "Transcription job started successfully",
                "job_name": job_name,
            }),
        }

    except Exception as e:
        print(f"Error starting transcription job: {str(e)}")
        raise e

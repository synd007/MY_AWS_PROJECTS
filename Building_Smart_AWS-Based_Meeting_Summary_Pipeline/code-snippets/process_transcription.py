import json
import os
import boto3

s3 = boto3.client("s3")

S3_BUCKET = os.environ["S3_BUCKET"]
INPUT_PREFIX = os.environ["INPUT_PREFIX"]
OUTPUT_PREFIX = os.environ["OUTPUT_PREFIX"]


def lambda_handler(event, context):
    try:
        detail = event["detail"]
        job_name = detail["TranscriptionJobName"]

        transcript_key = f"{INPUT_PREFIX}/{job_name}.json"

        print(f"Fetching transcript from: {transcript_key}")

        response = s3.get_object(Bucket=S3_BUCKET, Key=transcript_key)
        transcript_data = json.loads(response["Body"].read())

        transcript_text = transcript_data["results"]["transcripts"][0]["transcript"]

        words = transcript_text.split()
        word_count = len(words)
        num_questions = transcript_text.count("?")
        num_ai_mentions = transcript_text.lower().count("ai")
        avg_word_length = (
            sum(len(word) for word in words) / word_count if word_count > 0 else 0
        )

        analysis_result = {
            "job_name": job_name,
            "word_count": word_count,
            "num_questions": num_questions,
            "num_ai_mentions": num_ai_mentions,
            "avg_word_length": round(avg_word_length, 2),
            "original_transcript_snippet": transcript_text[:300],
        }

        output_key = f"{OUTPUT_PREFIX}/{job_name}_analysis.json"

        s3.put_object(
            Bucket=S3_BUCKET,
            Key=output_key,
            Body=json.dumps(analysis_result),
            ContentType="application/json",
        )

        print(f"Analysis saved to: {output_key}")

        return {
            "statusCode": 200,
            "body": json.dumps({
                "message": "Transcript processed successfully",
                "output": output_key
            }),
        }

    except Exception as e:
        print(f"Error processing transcript: {str(e)}")
        raise e

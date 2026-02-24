# Serverless Event-Driven Meeting Transcription Pipeline (AWS)

## 📌 Project Overview

This project implements a fully serverless, event-driven transcription
and analysis pipeline using AWS managed services.

When an audio file is uploaded to Amazon S3, the system automatically:

1.  Initiates a transcription job using Amazon Transcribe
2.  Waits for job completion via EventBridge
3.  Processes the transcript using AWS Lambda
4.  Stores structured analytical results back in S3

The solution demonstrates asynchronous workflow orchestration, secure
IAM role design, and scalable serverless architecture patterns without
provisioning or managing servers.

------------------------------------------------------------------------

## 🏗 Architecture Pattern

**Asynchronous Event-Driven Serverless Workflow**

This architecture eliminates polling, reduces idle compute cost, and
enables loose coupling between services. Each component reacts to events
instead of relying on synchronous execution chains.

------------------------------------------------------------------------

## 🧱 Architecture Diagram

*Add your architecture diagram inside the /architecture folder and
reference it here:*

![Architecture Diagram](architecture/architecture-diagram.png)

------------------------------------------------------------------------

## 🛠 Core AWS Services Used

-   Amazon S3
-   AWS Lambda
-   Amazon Transcribe
-   Amazon EventBridge
-   Amazon CloudWatch
-   AWS IAM

------------------------------------------------------------------------

## 🔄 End-to-End Workflow

### Step 1 --- Audio Upload

Audio file uploaded to:

    s3://<YOUR_BUCKET_NAME>/input/raw-audio/

Triggers Lambda via S3 Event Notification.

------------------------------------------------------------------------

### Step 2 --- Start Transcription (Lambda #1)

Function: `StartTranscriptionJob`

-   Reads environment variables
-   Calls `StartTranscriptionJob` via Boto3
-   Specifies transcript output location
-   Exits immediately (asynchronous design)

------------------------------------------------------------------------

### Step 3 --- Transcription Processing

Amazon Transcribe:

-   Retrieves audio from S3

-   Converts speech to text

-   Writes transcript JSON to:

    s3://`<YOUR_BUCKET_NAME>`{=html}/output/transcripts/

Emits job completion event.

------------------------------------------------------------------------

### Step 4 --- EventBridge Trigger

EventBridge listens for:

    TranscriptionJobStatus = COMPLETED

Triggers second Lambda function.

------------------------------------------------------------------------

### Step 5 --- Transcript Analysis (Lambda #2)

Function: `ProcessTranscriptionResults`

-   Reads transcript JSON

-   Computes analytics (word count, questions, AI mentions, avg word
    length)

-   Stores analysis to:

    s3://`<YOUR_BUCKET_NAME>`{=html}/output/analysis/

------------------------------------------------------------------------

## 📊 Example Output

``` json
{
  "job_name": "input_raw-audio_meeting-recording_m4a_1771541376",
  "word_count": 160,
  "num_questions": 0,
  "num_ai_mentions": 2,
  "avg_word_length": 4.84
}
```

------------------------------------------------------------------------

## 🔐 IAM Roles and Security Design

The architecture follows the Principle of Least Privilege.

### StartTranscriptionJob Role

-   transcribe:StartTranscriptionJob
-   s3:GetObject
-   s3:PutObject
-   s3:ListBucket

### ProcessTranscriptionResults Role

-   s3:GetObject (restricted to transcript prefix)
-   s3:PutObject (restricted to analysis prefix)

Separate roles reduce blast radius and improve security posture.

------------------------------------------------------------------------

## ⚙ Configuration Management

Environment variables used:

-   S3_BUCKET
-   OUTPUT_PREFIX
-   INPUT_PREFIX

Separates infrastructure configuration from code logic.

------------------------------------------------------------------------

## 📈 Scalability Characteristics

-   Lambda auto-scales per event
-   S3 supports unlimited storage
-   Transcribe supports concurrent jobs
-   EventBridge scales automatically

------------------------------------------------------------------------

## 🚀 Production Improvements

-   Dead Letter Queue for Lambda failures
-   S3 versioning
-   KMS encryption
-   CloudWatch alarms
-   Infrastructure as Code deployment
-   Multi-account environment separation

------------------------------------------------------------------------

## 🧩 Skills Demonstrated

-   Serverless Architecture Design
-   Event-Driven Workflow Orchestration
-   IAM Least Privilege Implementation
-   AWS Lambda (Python/Boto3)
-   Amazon Transcribe Integration
-   EventBridge Configuration
-   CloudWatch Monitoring

------------------------------------------------------------------------

## 👨🏽‍💻 Author

John Eyo\
Cloud Engineer \| AWS Architecture Enthusiast

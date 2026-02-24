# Serverless Event-Driven Meeting Transcription Pipeline (AWS)

## 📌 Project Overview

This project implements a fully serverless, event-driven meeting transcription and analysis pipeline using AWS managed services.

When an audio file is uploaded to Amazon S3, the system automatically:

1. Starts a transcription job using Amazon Transcribe
2. Waits for job completion via EventBridge
3. Processes the transcript using AWS Lambda
4. Stores structured analytical results back in S3

The solution demonstrates asynchronous workflow orchestration, secure IAM role design, event-driven architecture, and serverless scalability.

---

## 🏗 Architecture Pattern

Asynchronous Event-Driven Serverless Workflow

Architecture Flow:

1. Audio uploaded to S3
2. S3 triggers StartTranscriptionJob Lambda
3. Lambda starts Amazon Transcribe job
4. Transcribe writes transcript JSON to S3
5. EventBridge listens for job completion
6. EventBridge triggers ProcessTranscriptionResults Lambda
7. Analysis JSON written to S3

---

## 🛠 AWS Services Used

- Amazon S3
- AWS Lambda
- Amazon Transcribe
- Amazon EventBridge
- Amazon CloudWatch
- AWS IAM

---

## 📂 Repository Structure

aws-serverless-meeting-transcription-pipeline/
│
├── README.md
├── architecture/
│   └── architecture-diagram.png
│
├── documentation/
│   ├── s3-event-notification.png
│   ├── lambda-start-env.png
│   ├── cloudwatch-start-log.png
│   ├── eventbridge-rule.png
│   ├── lambda-process-env.png
│   ├── cloudwatch-process-log.png
│   ├── s3-transcript-output.png
│   ├── s3-analysis-output.png
│   ├── iam-start-policy.png
│   └── iam-process-policy.png
│
├── code/
│   ├── start_transcription.py
│   └── process_transcription.py
│
└── policies/

---

## 🚀 Deployment Steps

### Step 1 — Create S3 Bucket

Create an S3 bucket and the following prefixes:

input/raw-audio/
output/transcripts/
output/analysis/

---

### Step 2 — Create Lambda: StartTranscriptionJob

Runtime: Python 3.x

Environment Variables:

S3_BUCKET = your-bucket-name
OUTPUT_PREFIX = output/transcripts

Attach IAM permissions:

- transcribe:StartTranscriptionJob
- s3:GetObject
- s3:PutObject
- s3:ListBucket

Upload: start_transcription.py

---

### Step 3 — Configure S3 Event Notification

Trigger configuration:

- Event type: PUT
- Prefix: input/raw-audio/
- Suffix: .m4a
- Destination: StartTranscriptionJob Lambda

---

### Step 4 — Create Lambda: ProcessTranscriptionResults

Runtime: Python 3.x

Environment Variables:

S3_BUCKET = your-bucket-name
INPUT_PREFIX = output/transcripts
OUTPUT_PREFIX = output/analysis

Attach IAM permissions:

- s3:GetObject (restricted to transcripts prefix)
- s3:PutObject (restricted to analysis prefix)

Upload: process_transcription.py

---

### Step 5 — Create EventBridge Rule

Event Pattern:

Source: aws.transcribe
Detail Type: Transcribe Job State Change
TranscriptionJobStatus = COMPLETED

Target:
ProcessTranscriptionResults Lambda

---

## 🖥 AWS CLI / CloudShell Commands Used

Download sample audio:

wget https://raw.githubusercontent.com/pluralsight-cloud/Lab-Build-a-Smart-Meeting-Summarizer-Pipeline-using-AWS/refs/heads/main/meeting-recording.m4a -O meeting-recording.m4a

Create S3 folder structure:

aws s3api put-object --bucket <YOUR_BUCKET_NAME> --key output/
aws s3api put-object --bucket <YOUR_BUCKET_NAME> --key output/transcripts/
aws s3api put-object --bucket <YOUR_BUCKET_NAME> --key output/analysis/

Upload audio file:

aws s3 cp meeting-recording.m4a s3://<YOUR_BUCKET_NAME>/input/raw-audio/

Verify upload:

aws s3 ls s3://<YOUR_BUCKET_NAME>/input/raw-audio/

List entire bucket:

aws s3 ls s3://<YOUR_BUCKET_NAME> --recursive

Check transcription jobs:

aws transcribe list-transcription-jobs

---

## 🔐 IAM Security Design

The architecture follows the Principle of Least Privilege.

StartTranscriptionJob Role:

- transcribe:StartTranscriptionJob
- s3:GetObject
- s3:PutObject
- s3:ListBucket

ProcessTranscriptionResults Role:

- s3:GetObject (restricted to transcripts)
- s3:PutObject (restricted to analysis)

Separate roles reduce blast radius and enforce service boundaries.

---

## 📈 Scalability

- Lambda auto-scales per event
- S3 provides unlimited storage
- Transcribe supports concurrent jobs
- EventBridge scales automatically
- No server management required

---

## 🧹 Cleanup

To avoid AWS charges:

1. Delete Lambda functions
2. Delete EventBridge rule
3. Delete S3 bucket contents
4. Delete S3 bucket
5. Delete IAM roles

---

## 👨🏽‍💻 Author

John Eyo
Cloud Engineer | AWS Architecture Enthusiast

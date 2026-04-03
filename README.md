This project implements a serverless image labeling pipeline using Amazon Web Services (AWS). It automatically analyzes images uploaded to a cloud storage bucket and generates descriptive labels with confidence scores using machine learning.

The system eliminates manual tagging by leveraging AWS Rekognition and follows an event-driven architecture for real-time processing.

           Architecture

User Upload → Amazon S3 (images/)
                ↓ (trigger)
           AWS Lambda Function
                ↓
       Amazon Rekognition API
                ↓
      JSON Labels Generated
                ↓
        Amazon S3 (results/)

            Tech Stack
Amazon S3 – Image storage & trigger mechanism
AWS Lambda – Backend processing logic
Amazon Rekognition – Image analysis & labeling
IAM – Role-based secure access
CloudWatch Logs – Monitoring and debugging
Python (Boto3) – AWS SDK for implementation

              Workflow
User uploads an image to the images/ folder in S3
S3 event triggers the Lambda function
Lambda retrieves the image and sends it to Rekognition
Rekognition detects labels with confidence scores
Lambda formats the output into JSON
JSON file is stored in results/ folder

             Result sample
{
  "image": "images/buildings/22596.jpg",
  "labels": [
    {"Name": "City", "Confidence": 99.93},
    {"Name": "Metropolis", "Confidence": 98.74},
    {"Name": "Urban", "Confidence": 98.74},
    {"Name": "Bridge", "Confidence": 74.51},
    {"Name": "Condo", "Confidence": 63.02}
  ]
}

         IAM Permissions Required
AmazonRekognitionFullAccess
AmazonS3FullAccess
AWSLambda_FullAccess
CloudWatchLogsFullAccess


import json
import boto3

rekognition = boto3.client('rekognition')
s3 = boto3.client('s3')

def lambda_handler(event, context):
    bucket = event['Records'][0]['s3']['bucket']['name']
    image = event['Records'][0]['s3']['object']['key']

    response = rekognition.detect_labels(
        Image={'S3Object': {'Bucket': bucket, 'Name': image}},
        MaxLabels=10
    )

    labels = [{"Name": label['Name'], "Confidence": label['Confidence']} for label in response['Labels']]

    output = {
        "image": image,
        "labels": labels
    }

    s3.put_object(
        Bucket=bucket,
        Key=f"results/{image.split('/')[-1]}.json",
        Body=json.dumps(output)
    )

    return output

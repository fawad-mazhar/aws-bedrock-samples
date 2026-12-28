#!/usr/bin/python
# Using Stability AI Stable Image Control Structure, this generates realistic images from natural language.

import json
import boto3
import base64
import ulid
import os
from botocore.exceptions import ClientError

BLANK_CANVAS_PATH = os.path.join(os.path.dirname(__file__), 'blank_canvas.png')


def main(event):
    body  = json.loads(event['body']) 
    prompt = body['prompt']
    print(f"Prompt: {prompt}")

    bedrock_client = boto3.client("bedrock-runtime")

    model_id = "us.stability.stable-image-control-structure-v1:0"

    # Bedrock has no active text-to-image model, and this one requires an input image.
    # A blank canvas with control_strength 0 makes the prompt the only influence.
    with open(BLANK_CANVAS_PATH, 'rb') as f:
        blank_canvas = base64.b64encode(f.read()).decode()

    request = json.dumps({
        "prompt": prompt,
        "image": blank_canvas,
        "control_strength": 0,
        "output_format": "png"
    })

    # Invoke the model with the request.
    print(f'Requesting: {model_id}')
    try:
       response = bedrock_client.invoke_model(modelId=model_id, body=request)
    except ClientError as e:
        print(e)
        raise

    # Decode the response body.
    model_response = json.loads(response["body"].read())

    # A finish reason is only set when the image was not generated, e.g. content filtering.
    finish_reason = model_response["finish_reasons"][0]
    if finish_reason:
        raise RuntimeError(f"Image generation failed: {finish_reason}")

    # Extract the image data.
    base64_image_data = model_response["images"][0]
    image_data = base64.b64decode(base64_image_data)

    
    print('Image generated, writing to S3...')
    s3_bucket = os.environ['ASSETS_BUCKET'] 
    s3_key_name = ulid.ulid() + '.png'
    try:
        boto3.client('s3').put_object(
            Bucket=s3_bucket,
            Body=image_data,
            Key=s3_key_name
        )
    except ClientError as e:
        print(e)
        raise
    
    signed_url = boto3.client('s3').generate_presigned_url(
       'get_object', 
       Params={
           'Bucket': s3_bucket,
           'Key': s3_key_name
        }, 
        ExpiresIn=3600
    )
    
    print('Done!')
    return {
        'body': signed_url
    }


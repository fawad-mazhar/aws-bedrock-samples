#!/usr/bin/python
# Using Claude Sonnet 5.6 for summarizing text.

import boto3
import json
from botocore.exceptions import ClientError
from api.converse import get_response_text

def main(event):
    body  = json.loads(event['body']) 
    prompt = body['prompt']
    print(f"Prompt: {prompt}")

    client = boto3.client("bedrock-runtime")

    model_id = "us.anthropic.claude-sonnet-5-6"
    
    conversation = [
        {
            "role": "user",
            "content": [{"text": prompt}],
        }
    ]

    try:
        # Send the message to the model, using a basic inference configuration.
        response = client.converse(
            modelId=model_id,
            messages=conversation,
            inferenceConfig={"maxTokens": 4096}
        )

        # Extract and print the response text.
        response_text = get_response_text(response)
        return {
            'body': response_text
        }

    except (ClientError, Exception) as e:
        print(f"ERROR: Can't invoke '{model_id}'. Reason: {e}")
        raise

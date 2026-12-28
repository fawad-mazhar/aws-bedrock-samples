#!/usr/bin/python
# Starts a knowledge base ingestion job when a document is uploaded to S3.

import json
import boto3
import os
from botocore.exceptions import ClientError

def main(event):
    print(event)
    client = boto3.client('bedrock-agent')
    try:
        response = client.start_ingestion_job(
            dataSourceId=os.environ['DATA_SOURCE_ID'],
            knowledgeBaseId=os.environ['KNOWLEDGE_BASE_ID']
        )
        return response
    except ClientError as e:
        print(e)
        raise


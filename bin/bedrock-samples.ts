#!/usr/bin/env node
import 'source-map-support/register';
import * as cdk from 'aws-cdk-lib';
import { BedrockSamplesStack } from '../lib/bedrock-samples-stack';

const account = process.env.CDK_DEFAULT_ACCOUNT;
const region = 'us-west-2';

const app = new cdk.App();
new BedrockSamplesStack(app, 'bedrock-samples-dev', {
  env: {
    account,
    region,
  },
  stage: 'dev',
  prefix: 'hyphy-intel',
  knowledgeBaseEmbeddingModelArn: `arn:aws:bedrock:${region}::foundation-model/amazon.titan-embed-text-v2:0`,
  knowledgeBaseFoundationModelArn: `arn:aws:bedrock:${region}:${account}:inference-profile/us.anthropic.claude-sonnet-5-6`
})
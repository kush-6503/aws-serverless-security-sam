#!/usr/bin/env bash
set -euo pipefail
: "${AWS_REGION:?Set AWS_REGION}";: "${AWS_STACK:?Set AWS_STACK}"
BUCKET=$(aws cloudformation describe-stacks --stack-name "$AWS_STACK" --region "$AWS_REGION" --query 'Stacks[0].Outputs[?OutputKey==`FrontendBucketName`].OutputValue' --output text)
aws s3 rm "s3://${BUCKET}/" --recursive --region "$AWS_REGION"
sam delete --stack-name "$AWS_STACK" --region "$AWS_REGION" --no-prompts

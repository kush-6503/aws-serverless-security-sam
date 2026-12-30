#!/usr/bin/env bash
set -euo pipefail
: "${AWS_REGION:?Set AWS_REGION}"
: "${AWS_STACK:?Set AWS_STACK}"
: "${AWS_BUDGET_ACK:?Set AWS_BUDGET_ACK=yes only after reviewing costs}"
if [[ "$AWS_BUDGET_ACK" != yes ]];then echo 'Cost acknowledgement required';exit 1;fi
sam validate --lint
sam build
sam deploy --stack-name "$AWS_STACK" --region "$AWS_REGION" --capabilities CAPABILITY_IAM --resolve-s3 --no-confirm-changeset
BUCKET=$(aws cloudformation describe-stacks --stack-name "$AWS_STACK" --region "$AWS_REGION" --query 'Stacks[0].Outputs[?OutputKey==`FrontendBucketName`].OutputValue' --output text)
aws s3 cp frontend/index.html "s3://${BUCKET}/index.html" --region "$AWS_REGION" --content-type text/html
sam list stack-outputs --stack-name "$AWS_STACK" --region "$AWS_REGION"

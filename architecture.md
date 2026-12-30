# Actual modeled architecture
Client (API key) -> API Gateway REST (usage-plan throttling and quota) -> Lambda text counter -> CloudWatch logs/Errors alarm -> SNS. Separate private encrypted S3 bucket is provisioned as a case-study resource; Lambda does not access S3. CloudFront and UI are **not** present. API keys are NOT strong user identity; use Cognito/JWT or IAM for internet-facing production. Do not store sensitive documents here without further hardening.

## IAM scope
Lambda has only AWSLambdaBasicExecutionRole for logging. No S3 permissions or wildcard application access.

## Scaling and cost
Lambda bills requests and duration; API Gateway bills requests; log retention, alarms, SNS and S3 storage incur charges. AWS Free Tier depends on account. For an illustrative 100,000 requests at 128 MiB and 100 ms, compute volume is 1,250 GB-seconds before free allowances and other service charges. Verify region-specific costs in AWS Pricing Calculator; this is not a quote.

## Deployment validation checklist
`sam validate --lint`, `sam build`, `sam deploy --guided` with a restricted sandbox account; inspect resources, test with and without API key, verify alarms/logs, set AWS Budget alerts first, then `sam delete`. Not yet cloud-deployed by this package.

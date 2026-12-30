# AWS cost planning — illustrative only, NOT a current pricing quotation

Deployment can incur Lambda, API Gateway, CloudFront, S3, CloudWatch, Cognito and SNS charges. Model monthly cost by checking each service's *current regional prices* in AWS Pricing Calculator before deployment. Example quantities for a small sandbox (not observed usage):

| Cost driver | Example quantity per month | Main variable |
|---|---|---|
| API Gateway | 10,000 calls | Request tier and region |
| Lambda | 10,000 invocations, 128 MB, 200 ms mean | GB-seconds and free tier |
| CloudFront | 1 GB egress, 10,000 requests | Region and data transfer |
| S3 | 0.1 GB storage, 10,000 GET requests | Storage class and requests |
| CloudWatch | 1 dashboard, logs, 1 alarm | Dashboard, storage and alarm rates |
| Cognito | 2 sandbox users | Monthly active users/pricing tier |
| SNS | Up to 10 alarm messages | Email and topic notifications |

**No USD estimate was quoted because current region-specific tariffs were not verified.** Set an AWS Budget alert and a strict daily traffic cap. After testing, empty S3 buckets and delete the CloudFormation stack and any manually created API keys, user pool clients or monitoring resources.

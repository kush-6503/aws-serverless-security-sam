# AWS Serverless Security Architecture (SAM)

**Stack:** AWS SAM · CloudFront · S3 · API Gateway · Cognito · Lambda · CloudWatch · SNS

Infrastructure as code for an authenticated serverless API: CloudFront with Origin Access Control, private S3, API Gateway with Cognito, Lambda, CloudWatch alarm and dashboard, and SNS alerts (12 declared resources in `template.yaml`).

```mermaid
flowchart LR
  U[User] --> CF[CloudFront + OAC] --> S3[(Private S3)]
  U --> Cog[Cognito]
  U -->|token| API[API Gateway] --> L[Lambda]
  L --> CW[CloudWatch alarm and dashboard] --> SNS[SNS email]
```

## Status
**Not deployed.** 9 local handler and template tests pass (December 2026). The Lambda performs simple character and word counts; the focus of the project is the infrastructure.

## Run
```bash
pip install pytest boto3
python -m pytest -q
```
`deploy.sh` and `teardown.sh` use the AWS SAM CLI. Deploying can incur AWS charges; see `COST_ESTIMATE.md`.

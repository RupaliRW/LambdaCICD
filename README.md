# Lambda CICD Repository

This repository contains a sample AWS Lambda ingestion function and a CloudFormation-driven CI/CD pipeline using AWS CodePipeline.

## Contents

- `lambda_function.py`: Lambda handler that fetches JSON data and writes it to S3.
- `cfn/pipeline-template.yaml`: CloudFormation template that creates the CodePipeline, CodeBuild project, and artifact bucket.
- `cfn/lambda-stack.yaml`: CloudFormation template deployed by the pipeline to create the Lambda function.
- `buildspec.yml`: Buildspec used by CodeBuild to build the requests Lambda layer and validate CloudFormation templates.
- `requirements-layer.txt`: Dependencies installed into the Lambda layer.

## Setup steps

1. Initialize the repository locally:

   ```powershell
   git init
   git add .
   git commit -m "Initial Lambda CICD scaffold"
   ```

2. Create a GitHub repository and push this code to it:

   ```powershell
   git remote add origin https://github.com/<YOUR_USER>/<YOUR_REPO>.git
   git branch -M main
   git push -u origin main
   ```

3. Create an AWS CodeStar Connections GitHub connection in the AWS Console.
   - Note the Connection ARN.
   - Authorize access to your repository.

4. Deploy the pipeline CloudFormation stack:

   ```powershell
   aws cloudformation deploy \
     --template-file cfn/pipeline-template.yaml \
     --stack-name LambdaCICD-Pipeline \
     --parameter-overrides \
       GitHubConnectionArn=arn:aws:codestar-connections:<region>:<account-id>:connection/<id> \
       GitHubRepositoryOwner=<github-owner> \
       GitHubRepositoryName=<github-repo> \
       GitHubBranch=main \
       LambdaExecutionRoleArn=arn:aws:iam::<account-id>:role/ingestion2502-role-aqh1n7xn \
       DataBucketName=bdtraining250226 \
     --capabilities CAPABILITY_NAMED_IAM
   ```

5. After the stack is created, the pipeline will automatically run.
   - The pipeline source stage polls GitHub.
   - CodeBuild validates the CloudFormation templates.
   - CloudFormation deploys `cfn/lambda-stack.yaml`.

## After creating the files

- Push every code change to GitHub.
- The pipeline will trigger on new commits to `main`.
- The deploy stage updates the Lambda stack automatically.

## Notes

- `lambda_function.py` uses `requests` and the pipeline packages `requests` into a Lambda layer.
- The Lambda stack now deploys the Lambda function code from an S3 zip package rather than duplicating the source in `cfn/lambda-stack.yaml`.
- This is the recommended best practice: keep source in one file and package it separately for Lambda deployment.
- The Lambda stack creates an AWS::Lambda::LayerVersion named `requests-layer` from the build output.
- The Lambda stack expects the existing IAM role `ingestion2502-role-aqh1n7xn` to have the required S3 permissions.
- If you want to change the bucket, update `DataBucketName` when deploying the pipeline stack.

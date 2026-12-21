# Why this file is needed:
# The CI build job pushes this image to ECR. serverless.yaml then points the
# Lambda at that image, same pattern as Sokin. This must be an AWS Lambda
# image, not a uvicorn container, or Lambda cannot start it.

FROM public.ecr.aws/lambda/python:3.12

COPY requirements-lambda.txt .
RUN pip install --no-cache-dir -r requirements-lambda.txt

COPY src ${LAMBDA_TASK_ROOT}/src

CMD ["src.handler.handler"]

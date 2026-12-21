# Why this file is needed:
# Lambda cannot run uvicorn/FastAPI directly. serverless.yaml points here
# (`src.handler.handler`). Mangum converts API Gateway events into FastAPI
# requests so every URL in src/main.py keeps working after deploy.

from mangum import Mangum

from src.main import app

handler = Mangum(app, lifespan="off")

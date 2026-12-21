# Why this file is needed:
# src/main.py imports `from src import decimal_calculator`, and the Lambda
# handler is `src.handler.handler`. This file makes `src` a Python package
# so those imports work inside the Lambda container image.

import time

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from src import decimal_calculator

app = FastAPI(
    title="Practice Utilities API",
    version="1.0.0",
    description="FastAPI app wrapping the time utility and decimal calculator, used to practise OpenAPI generation.",
)


class OperandsRequest(BaseModel):
    a: float = Field(..., description="First number", examples=[10.5])
    b: float = Field(..., description="Second number", examples=[2])


class CalculationResponse(BaseModel):
    operation: str = Field(..., description="Operation that was performed", examples=["addition"])
    a: float
    b: float
    result: float
    message: str = Field(default="v2", description="Response version marker", examples=["v2"])


class TimeResponse(BaseModel):
    time: str = Field(..., description="Current time (HH:MM:SS)", examples=["14:30:05"])
    message: str = Field(default="v2", description="Response version marker", examples=["v2"])


class DateResponse(BaseModel):
    date: str = Field(..., description="Current date (DD-MM-YYYY)", examples=["16-12-2026"])
    message: str = Field(default="v2", description="Response version marker", examples=["v2"])


class DayResponse(BaseModel):
    day: str = Field(..., description="Current day name", examples=["Wednesday"])
    message: str = Field(default="v2", description="Response version marker", examples=["v2"])


class HealthResponse(BaseModel):
    status: str = Field(..., examples=["ok"])
    message: str = Field(default="v2", description="Response version marker", examples=["v2"])


@app.get("/health", response_model=HealthResponse, tags=["system"], summary="Health check")
def health() -> HealthResponse:
    print("this is health 1")
    return HealthResponse(status="ok")


@app.get("/time", response_model=TimeResponse, tags=["time"], summary="Current time")
def get_current_time() -> TimeResponse:
    return TimeResponse(time=time.strftime("%H:%M:%S"))


@app.get("/date", response_model=DateResponse, tags=["time"], summary="Current date")
def get_current_date() -> DateResponse:
    return DateResponse(date=time.strftime("%d-%m-%Y"))


@app.get("/day", response_model=DayResponse, tags=["time"], summary="Current day name")
def get_current_day() -> DayResponse:
    return DayResponse(day=time.strftime("%A"))


@app.post("/calculator/add", response_model=CalculationResponse, tags=["calculator"], summary="Add two numbers")
def add(body: OperandsRequest) -> CalculationResponse:
    result = decimal_calculator.addition(body.a, body.b)
    return CalculationResponse(operation="addition", a=body.a, b=body.b, result=result)


@app.post("/calculator/subtract", response_model=CalculationResponse, tags=["calculator"], summary="Subtract b from a")
def subtract(body: OperandsRequest) -> CalculationResponse:
    result = decimal_calculator.subtraction(body.a, body.b)
    return CalculationResponse(operation="subtraction", a=body.a, b=body.b, result=result)


@app.post(
    "/calculator/multiply", response_model=CalculationResponse, tags=["calculator"], summary="Multiply two numbers"
)
def multiply(body: OperandsRequest) -> CalculationResponse:
    result = decimal_calculator.multiplication(body.a, body.b)
    return CalculationResponse(operation="multiplication", a=body.a, b=body.b, result=result)


@app.post(
    "/calculator/divide",
    response_model=CalculationResponse,
    tags=["calculator"],
    summary="Divide a by b",
    responses={400: {"description": "Division by zero"}},
)
def divide(body: OperandsRequest) -> CalculationResponse:
    if body.b == 0:
        raise HTTPException(status_code=400, detail="Division by zero is not allowed.")
    result = decimal_calculator.division(body.a, body.b)
    return CalculationResponse(operation="division", a=body.a, b=body.b, result=result)

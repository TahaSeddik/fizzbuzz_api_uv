from typing import Annotated

from fastapi import FastAPI, Query

from app.service import build_fizzbuzz

app = FastAPI(title="FizzBuzz API", version="1.0.0")

PositiveInt = Annotated[int, Query(gt=0)]
NonEmptyStr = Annotated[str, Query(min_length=1)]


@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "FizzBuzz API is running"}


@app.get("/fizzbuzz", response_model=list[str])
def get_fizzbuzz(
    int1: PositiveInt,
    int2: PositiveInt,
    limit: PositiveInt,
    str1: NonEmptyStr,
    str2: NonEmptyStr,
) -> list[str]:
    return build_fizzbuzz(int1=int1, int2=int2, limit=limit, str1=str1, str2=str2)

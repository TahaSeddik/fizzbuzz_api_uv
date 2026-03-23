# FizzBuzz API

A FastAPI implementation of the technical assessment.

## Requirements

- Python 3.11+
- [uv](https://github.com/astral-sh/uv)

## Install dependencies

```bash
uv sync
```

## Run the server

```bash
uv run uvicorn app.main:app --reload
```

The API will be available at:

- `http://127.0.0.1:8000`
- `http://127.0.0.1:8000/docs`

## Example request

```bash
curl "http://127.0.0.1:8000/fizzbuzz?int1=3&int2=5&limit=15&str1=Fizz&str2=Buzz"
```

## Run tests

```bash
uv run pytest
```

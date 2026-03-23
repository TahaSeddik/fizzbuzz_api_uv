from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_endpoint() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "FizzBuzz API is running"}


def test_fizzbuzz_example() -> None:
    response = client.get(
        "/fizzbuzz",
        params={
            "int1": 3,
            "int2": 5,
            "limit": 15,
            "str1": "Fizz",
            "str2": "Buzz",
        },
    )

    assert response.status_code == 200
    assert response.json() == [
        "1",
        "2",
        "Fizz",
        "4",
        "Buzz",
        "Fizz",
        "7",
        "8",
        "Fizz",
        "Buzz",
        "11",
        "Fizz",
        "13",
        "14",
        "FizzBuzz",
    ]


def test_fizzbuzz_both_multiples() -> None:
    response = client.get(
        "/fizzbuzz",
        params={
            "int1": 2,
            "int2": 4,
            "limit": 8,
            "str1": "Foo",
            "str2": "Bar",
        },
    )

    assert response.status_code == 200
    assert response.json() == ["1", "Foo", "3", "FooBar", "5", "Foo", "7", "FooBar"]


def test_rejects_non_positive_values() -> None:
    response = client.get(
        "/fizzbuzz",
        params={
            "int1": 0,
            "int2": 5,
            "limit": 15,
            "str1": "Fizz",
            "str2": "Buzz",
        },
    )

    assert response.status_code == 422


def test_rejects_empty_strings() -> None:
    response = client.get(
        "/fizzbuzz",
        params={
            "int1": 3,
            "int2": 5,
            "limit": 15,
            "str1": "",
            "str2": "Buzz",
        },
    )

    assert response.status_code == 422

def build_fizzbuzz(int1: int, int2: int, limit: int, str1: str, str2: str) -> list[str]:
    result: list[str] = []

    for number in range(1, limit + 1):
        value = ""

        if number % int1 == 0:
            value += str1
        if number % int2 == 0:
            value += str2

        result.append(value or str(number))

    return result

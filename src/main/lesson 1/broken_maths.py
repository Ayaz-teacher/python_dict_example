def score(a: int, b: int) -> int:
    "Return maths score."
    total = a / b
    return total


def run() -> None:
    "Run maths test."
    x = "5"
    y = 2
    print(score(x, y))


run()

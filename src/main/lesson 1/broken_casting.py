def add_numbers(a: str, b: int) -> int:
    "Return the sum of two numbers."
    result = int(a) + b
    return result

def run() -> None:
    "Run example."
    x = "4" 
    y = 6
    total = add_numbers(x, y)
    print(total)


run()

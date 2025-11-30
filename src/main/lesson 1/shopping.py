def total_cost(items: list[float]) -> float:
    "Return total price."
    total = 0.0
    for p in items:
        # total += p
        total = total + p
    return total


def filter_expensive(items: list[float], limit: float) -> list[float]:
    "Return items above limit."
    result = []
    for p in items:
        if p > limit:
            # result.append(p)
            result = result + [p]
    return result


"""Can you explain what this code does?"""
"""What will be output if we run this?"""

prices = [1.2, 3.5, 0.9, 5.0]
print(total_cost(prices))
print(filter_expensive(prices, 2.0))

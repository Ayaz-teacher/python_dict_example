# size = 12
# toppings = ["cheese", "mushrooms", "olives"]

def make_pizza(size: int, toppings: list[str]) -> None:  
    "Print pizza order details."
    print(f"Size: {size}") # size = 7 - Size 7
    print("Toppings:") # Toppings:
    for t in toppings: # toppings = ["cheese"]
        print(f"- {t}") # - cheese

make_pizza(12, ["cheese", "mushrooms", "olives"])

def cost(size: int = 5, toppings: list[str] = ["cheese", "mushrooms", "olives"]) -> float:
    "Return pizza cost."
    base = 5.0 + size * 0.5 # 7.5 
    extra = len(toppings) * 1.0 # 3
    return base + extra 

print(cost(5, ["cheese", "mushrooms", "olives"]))

"""Can you explain what this code does?"""
"""What will be output if we run this?"""

# order_size = 12
# order_toppings = ["cheese", "mushrooms", "olives"]

# make_pizza(order_size, order_toppings)
# print(cost(order_size, order_toppings))
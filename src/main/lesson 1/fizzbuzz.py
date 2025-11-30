def fizzbuzz(n: int) -> None:
    "Print FizzBuzz depending on the divisable number."
    if n % 15 == 0:
        print("FizzBuzz")
    elif n % 3 == 0:
        print("Fizz")
    elif n % 5 == 0:
        print("Buzz")
    else:
        print(n)

"""Can you explain what this code does?"""
"""What will be output if we run this?"""
fizzbuzz(5)


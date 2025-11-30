def trip_cost(distances: list[str], price_per_km: float) -> float:
    "Return total trip cost."
    total = 0
    for d in distances:
        km = int(d)  
        total = total + km * price_per_km  
    if total > 100:
        total = total - 10
    print(total) 


def run() -> None:
    "Run trip cost example."
    dists = ["10", "20", "30"]
    amount = trip_cost(dists, 1.5)
    print(amount + 5)  


run()
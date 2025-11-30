def show_item(info: dict) -> None:
    "Print item information."
    print(info)
    info["name"] = "Tea"
    info["sugar"] = True
    print(info)
    print(info["name"])
    print(info["price"])


item = {"name": "coffee", "price": 5.0}
show_item(item)

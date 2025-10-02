import httpx

from main import Category, Item

# Retrieve all items
print("Retrieve all items")
print(httpx.get("http://127.0.0.1:8000").json())

# Retrieve a specific item by id
print("\nRetrieve a specific item")
print(httpx.get("http://127.0.0.1:8000/items/0").json())
print(httpx.get("http://127.0.0.1:8000/items/1").json())
print(httpx.get("http://127.0.0.1:8000/items/2").json())

# Retrieve a non-existent item
print("\nRetrieve a non-existent item")
print(httpx.get("http://127.0.0.1:8000/items/3").json())

# Retrieve an item with a non-integer id (thanks, Pydantic)
print("\nRetrieve an item with a non-integer id")
print(httpx.get("http://127.0.0.1:8000/items/zork").json())

# Retrieve an item by name
print("\nRetrieve an item by name")
print(httpx.get("http://127.0.0.1:8000/items?name=Nails").json())

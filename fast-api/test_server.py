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

# Add a new item
print("\nAdd a new item")
print(httpx.post("http://127.0.0.1:8000/",
                 json={'id': 3,
                       'name': "Level",
                       'price': 24.99,
                       'count': 10,
                       'category': Category.TOOLS.value}).json())

# Add an erroneous duplicate item
print("\nAdd an erroneous duplicate item")
print(httpx.post("http://127.0.0.1:8000/",
                 json={'id': 2,
                       'name': "Level",
                       'price': 24.99,
                       'count': 10,
                       'category': Category.TOOLS.value}).json())

# Update an existing item
print("\nUpdate an existing item")
print(httpx.put("http://127.0.0.1:8000/update/0?count=9001").json())
print("\nAll items after update")
print(httpx.get("http://127.0.0.1:8000").json())

# Update a non-existing item
print("\nUpdate a non-existing item")
print(httpx.put("http://127.0.0.1:8000/update/42?price=2.99").json())

# Nothing updated
print("\nNothing updated")
print(httpx.put("http://127.0.0.1:8000/update/2").json())

# Delete an existing item
print("\nDelete an existing item")
print(httpx.delete("http://127.0.0.1:8000/delete/1").json())
print("\nAll items after delete")
print(httpx.get("http://127.0.0.1:8000").json())


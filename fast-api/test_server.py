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

# Retrieve an item by count
print("\nRetrieve an item by count")
print(httpx.get("http://127.0.0.1:8000/items?count=20").json())

# Retrieve items by category
print("\nRetrieve items by category")
print(httpx.get("http://127.0.0.1:8000/items?category=tools").json())

# Retrieve an item by invalid count
print("\nRetrieve an item by invalid count")
print(httpx.get("http://127.0.0.1:8000/items?count=hello").json())

# Retrieve items by non-existent category
print("\nRetrieve items by non-existent category")
print(httpx.get("http://127.0.0.1:8000/items?category=ingredient").json())

# Add a new item
print("\nAdd a new item")
print(httpx.post("http://127.0.0.1:8000/",
                 json={'id': 4,
                       'name': "Screwdriver",
                       'price': 3.99,
                       'count': 10,
                       'category': "tools"}).json())

# Add an erroneous duplicate item
print("\nAdd an erroneous duplicate item")
print(httpx.post("http://127.0.0.1:8000/",
                 json={'id': 2,
                       'name': "Screwdriver",
                       'price': 3.99,
                       'count': 10,
                       'category': "tools"}).json())

# Update an existing item
print("\nUpdate an existing item")
print(httpx.put("http://127.0.0.1:8000/items/0?count=9001").json())
print("\nAll items after update")
print(httpx.get("http://127.0.0.1:8000").json())

# Update a non-existing item
print("\nUpdate a non-existing item")
print(httpx.put("http://127.0.0.1:8000/items/42?price=2.99").json())

# Nothing updated
print("\nNothing updated")
print(httpx.put("http://127.0.0.1:8000/items/2").json())

# Delete an existing item
print("\nDelete an existing item")
print(httpx.delete("http://127.0.0.1:8000/items/1").json())
print("\nAll items after delete")
print(httpx.get("http://127.0.0.1:8000").json())


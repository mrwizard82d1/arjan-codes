from enum import Enum

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Creates an instance of the FastAPI.
#
# Use this instance to add routes.
app = FastAPI()


class Category(Enum):
    """Categories of items."""
    TOOLS = "tools"
    CONSUMABLES = "consumables"


class Item(BaseModel):
    """Models a single item."""
    name: str
    price: float
    count: int
    id: int
    category: Category


# Items in our "inventory"
#
# Because we are "keeping things simple," we create a simple type for our data.
# If we were using an actual database, we might use SQLAlchemy, which integrates
# well with `Pydantic`.
items = {
    0: Item(name="Hammer", price=9.99, count=20, id=0, category=Category.TOOLS),
    1: Item(name="Pliers", price=5.99, count=20, id=1, category=Category.TOOLS),
    2: Item(name="Nails", price=1.99, count=100, id=2, category=Category.CONSUMABLES),
}

# FastAPI handles JSON serialization and deserialization for us.
# We can simply use built-in python and Pydantic types. In our particular case,
# we will use the type, `dict[str, dict[int, Item]]`.
@app.get("/")
async def index() -> dict[str, dict[int, Item]]:
    return {"items": items}

@app.get("/items/{item_id}")
def query_item_by_id(item_id: int) -> Item:
    if item_id not in items:
        raise HTTPException(status_code=404, detail=f"Item with {item_id=} not found")
    return items[item_id]

# Function parameters that are not path parameters can be specified as
# query parameters in the request. Here, we can query items like this:
# `/items?count=20`
#
# This type is a dictionary containing the user's query parameters.
Selection = dict[
    str, str | int | float | Category | None
]

# A query with parameters
@app.get("/items/")
def query_item_by_parameters(
        name: str | None = None,
        price: float | None = None,
        count: int | None = None,
        category: Category | None = None,
) -> dict[str, Selection | list[Item]]:
    def check_item(item: Item) -> bool:
        check_item_result = all(
            (
                name is None or item.name == name,
                price is None or item.price == price,
                count is None or item.count == count,
                category is None or item.category == category,
            )
        )
        return check_item_result

    selection = [item for item in items.values() if check_item(item)]
    print(f"{selection=}")

    result = {
        "query": {"name": name, "price": price, "count": count, "category": category},
        "selection": selection,
    }
    print(f"query_item_by_parameters() returns {result=}")
    return result

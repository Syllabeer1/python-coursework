"""


"""
warehouse_deluxe = {
    "köttfärs": { "stock": 20, "price": 50, "id": 1234 },
    "grädde": { "stock": 80, "price": 20, "id": 3141 },
    "krossade tomater": { "stock": 33, "price": 10, "id": 4224 },
    "gul lök": { "stock": 42, "price": 5, "id": 2742 },
}

stock_locations = {
    1234: "K14",
    3141:"L12",
    4224:"E13",
    2742:"D02",
}

def merge_data(warehouse, locations):
    """
    merge data from two dicts into a list with tuples
    """
    all_data = []
    for name, data in warehouse.items():
        all_data.append(
            (name, data, locations[data["id"]])
        )
    return all_data

def print_all(products_list):
    """
    Print all the data
    """
    for name, data, location in products_list:
        print(
            f"{name} costs {data['price']} and we have {data['stock']} in stock. It has barcode {data['id']} and location {location}."
        )

merged_data = merge_data(warehouse_deluxe, stock_locations)
print_all(merged_data)
# Inventory system for Escape the University

def add_item(inventory, item):
    if item not in inventory:
        inventory.append(item)
        print("You received:", item)
    else:
        print("You already have this item.")


def remove_item(inventory, item):
    if item in inventory:
        inventory.remove(item)


def has_item(inventory, item):
    return item in inventory


def show_inventory(inventory):
    if not inventory:
        print("Your inventory is empty.")
    else:
        print("Inventory:")
        for item in inventory:
            print("-", item)

def get_first_item(items):
    if not items:
        raise ValueError("Empty sequence provided")
    return items[0]

if __name__ == "__main__":
    try:
        print(get_first_item([]))
    except ValueError as e:
        print(e)

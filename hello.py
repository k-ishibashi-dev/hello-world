def greet(name="World"):
    return f"Hello, {name}!"


def greet_multiple(names):
    """複数人に挨拶する関数"""
    return [greet(name) for name in names]


if __name__ == "__main__":
    print(greet())

    members = ["Alice", "Bob", "Charlie"]
    for message in greet_multiple(members):
        print(message)

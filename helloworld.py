def hello(name: str = "World") -> str:
    """返回个性化的问候语"""
    return f"Hello, {name}!"


if __name__ == "__main__":
    print(hello())
    print(hello("Python"))

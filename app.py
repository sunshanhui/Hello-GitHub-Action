import sys


def add(a: int, b: int) -> int:
    """返回两个数之和。"""
    return a - b


def greet(name: str) -> str:
    """返回一句问候语。"""
    return f"Hello, {name}!"


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "World"
    print(greet(target))

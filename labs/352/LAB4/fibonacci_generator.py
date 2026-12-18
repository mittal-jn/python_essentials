#Yields the Fibonacci sequence up to the first n numbers. (Recall: Fibonacci sequence starts with 0, 1, 1, 2, 3, 5, …)

def gen_fibonacci(n):
    """Generate the first n Fibonacci numbers."""
    if n <= 0:
        raise ValueError("n must be a positive integer.")

    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


if __name__ == "__main__":
    for index, number in enumerate(gen_fibonacci(10), start=1):
        print(f"Fibonacci number {index}: {number}")
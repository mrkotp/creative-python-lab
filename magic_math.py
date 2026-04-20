"""
Magic Math Module

Provides Fibonacci sequence generation and prime number checking.
"""


class FibonacciGenerator:
    """Generate Fibonacci sequences with various options."""

    def __init__(self):
        self.sequence = [0, 1]

    def generate(self, count: int) -> list[int]:
        """
        Generate a Fibonacci sequence of specified length.

        Args:
            count: Number of elements to generate (minimum 2)

        Returns:
            List of Fibonacci numbers
        """
        if count <= 0:
            return []
        if count == 1:
            return [0]
        if count == 2:
            return self.sequence[:2]

        result = self.sequence[:2]
        for _ in range(2, count):
            next_val = result[-1] + result[-2]
            result.append(next_val)
        return result

    def generate_up_to(self, max_value: int) -> list[int]:
        """
        Generate Fibonacci sequence up to a maximum value.

        Args:
            max_value: Upper limit for sequence values

        Returns:
            List of Fibonacci numbers not exceeding max_value
        """
        if max_value < 0:
            return []
        if max_value < 1:
            return [0]

        result = [0, 1]
        while True:
            next_val = result[-1] + result[-2]
            if next_val > max_value:
                break
            result.append(next_val)
        return result


def is_prime(n: int) -> bool:
    """
    Check if a number is prime.

    Args:
        n: Integer to check

    Returns:
        True if n is prime, False otherwise
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


if __name__ == "__main__":
    # Demo usage
    fib = FibonacciGenerator()
    print("First 10 Fibonacci numbers:", fib.generate(10))
    print("Fibonacci up to 100:", fib.generate_up_to(100))
    print("\nPrime check examples:")
    test_numbers = [2, 3, 4, 17, 20, 23, 100]
    for num in test_numbers:
        print(f"  {num} is {'prime' if is_prime(num) else 'not prime'}")

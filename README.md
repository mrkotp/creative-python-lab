# Creative Python Lab

A Python laboratory featuring mathematical utilities including Fibonacci sequence generation and prime number checking.

## Features

- **FibonacciGenerator Class**: Generate Fibonacci sequences with flexible options
  - Generate by count (e.g., first 10 numbers)
  - Generate up to a maximum value
- **Prime Checker**: Efficient primality testing function

## How to Run

### Prerequisites

- Python 3.8 or higher

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/mrkotp/creative-python-lab.git
   cd creative-python-lab
   ```

2. Run the script:
   ```bash
   python magic_math.py
   ```

### Usage Examples

```python
from magic_math import FibonacciGenerator, is_prime

# Generate Fibonacci sequences
fib = FibonacciGenerator()
print(fib.generate(10))        # First 10 Fibonacci numbers
print(fib.generate_up_to(100)) # Fibonacci numbers <= 100

# Check if a number is prime
print(is_prime(17))  # True
print(is_prime(20))  # False
```

## License

MIT License

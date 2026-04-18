import pytest
import importlib.util
import sys
import os

# The module file is named "math._utils.py" (dot in name),
# which prevents standard Python imports. Load it dynamically.
_spec = importlib.util.spec_from_file_location(
    "math_utils",
    os.path.join(os.path.dirname(__file__), "..", "math._utils.py"),
)
_module = importlib.util.module_from_spec(_spec)
sys.modules["math_utils"] = _module
_spec.loader.exec_module(_module)

generate_fibonacci = _module.generate_fibonacci
factorial = _module.factorial


# --- generate_fibonacci ---

class TestGenerateFibonacci:
    """Tests for the generate_fibonacci function."""

    def test_fibonacci_zero_elements(self):
        """Should return an empty list when n is 0."""
        assert generate_fibonacci(0) == []

    def test_fibonacci_one_element(self):
        """Should return [0] when n is 1."""
        assert generate_fibonacci(1) == [0]

    def test_fibonacci_two_elements(self):
        """Should return [0, 1] when n is 2."""
        assert generate_fibonacci(2) == [0, 1]

    def test_fibonacci_five_elements(self):
        """Should return the first 5 Fibonacci numbers."""
        assert generate_fibonacci(5) == [0, 1, 1, 2, 3]

    def test_fibonacci_ten_elements(self):
        """Should return the first 10 Fibonacci numbers."""
        expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
        assert generate_fibonacci(10) == expected

    def test_fibonacci_negative_raises_value_error(self):
        """Should raise ValueError for negative input."""
        with pytest.raises(ValueError, match="non-negative integer"):
            generate_fibonacci(-1)

    def test_fibonacci_negative_large_raises_value_error(self):
        """Should raise ValueError for large negative input."""
        with pytest.raises(ValueError, match="non-negative integer"):
            generate_fibonacci(-100)

    def test_fibonacci_returns_list(self):
        """Should always return a list type."""
        result = generate_fibonacci(3)
        assert isinstance(result, list)

    def test_fibonacci_sequence_property(self):
        """Each element should be the sum of the two preceding ones."""
        result = generate_fibonacci(15)
        for i in range(2, len(result)):
            assert result[i] == result[i - 1] + result[i - 2]

    def test_fibonacci_large_input(self):
        """Should handle reasonably large input without error."""
        result = generate_fibonacci(50)
        assert len(result) == 50
        assert result[0] == 0
        assert result[1] == 1


# --- factorial ---

class TestFactorial:
    """Tests for the factorial function."""

    def test_factorial_zero(self):
        """Factorial of 0 should be 1."""
        assert factorial(0) == 1

    def test_factorial_one(self):
        """Factorial of 1 should be 1."""
        assert factorial(1) == 1

    def test_factorial_small_positive(self):
        """Factorial of 5 should be 120."""
        assert factorial(5) == 120

    def test_factorial_ten(self):
        """Factorial of 10 should be 3628800."""
        assert factorial(10) == 3628800

    def test_factorial_large_number(self):
        """Factorial of 20 should be 2432902008176640000."""
        assert factorial(20) == 2432902008176640000

    def test_factorial_negative_raises_value_error(self):
        """Should raise ValueError for negative input."""
        with pytest.raises(ValueError, match="not defined for negative"):
            factorial(-1)

    def test_factorial_negative_large_raises_value_error(self):
        """Should raise ValueError for large negative input."""
        with pytest.raises(ValueError, match="not defined for negative"):
            factorial(-50)

    def test_factorial_returns_integer(self):
        """Factorial should return an integer."""
        assert isinstance(factorial(7), int)

    def test_factorial_consecutive_relation(self):
        """factorial(n) == n * factorial(n-1) for n > 0."""
        for n in range(1, 10):
            assert factorial(n) == n * factorial(n - 1)

import pytest
from myvar import add
class TestAdd:
    """Test cases for the add function."""
    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        assert add(2, 3) == 5
        assert add(10, 15) == 25
        assert add(1, 1) == 2
    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        assert add(-2, -3) == -5
        assert add(-10, -5) == -15
        assert add(-1, -1) == -2
    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        assert add(5, -3) == 2
        assert add(-5, 3) == -2
        assert add(10, -10) == 0
    def test_add_with_zero(self):
        """Test adding with zero."""
        assert add(0, 5) == 5
        assert add(5, 0) == 5
        assert add(0, 0) == 0
        assert add(-5, 0) == -5
    def test_add_floats(self):
        """Test adding floating point numbers."""
        assert add(2.5, 3.7) == 6.2
        assert add(-1.5, 2.5) == 1.0
        assert add(0.1, 0.2) == pytest.approx(0.3)  # Handle floating point precision
    def test_add_large_numbers(self):
        """Test adding large numbers."""
        assert add(1000000, 2000000) == 3000000
        assert add(-1000000, -2000000) == -3000000

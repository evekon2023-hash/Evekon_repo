# Evekon_repo

First test repo.

---

## Calculator Utility

A Python calculator utility is available in `src/calculator.py`.

### Available Operations

| Method | Description | Example |
|---|---|---|
| `add(a, b)` | Addition | `calc.add(3, 4)` → `7` |
| `subtract(a, b)` | Subtraction | `calc.subtract(10, 3)` → `7` |
| `multiply(a, b)` | Multiplication | `calc.multiply(3, 4)` → `12` |
| `divide(a, b)` | Division | `calc.divide(10, 2)` → `5.0` |
| `modulo(a, b)` | Modulo (remainder) | `calc.modulo(10, 3)` → `1` |
| `power(base, exp)` | Exponentiation | `calc.power(2, 8)` → `256` |
| `sqrt(a)` | Square root | `calc.sqrt(9)` → `3.0` |

### Usage

```python
from src.calculator import Calculator

calc = Calculator()

# Basic arithmetic
print(calc.add(3, 4))        # 7
print(calc.subtract(10, 3))  # 7
print(calc.multiply(3, 4))   # 12
print(calc.divide(10, 2))    # 5.0

# Extended operations
print(calc.modulo(10, 3))    # 1
print(calc.power(2, 8))      # 256
print(calc.sqrt(9))          # 3.0
```

### Edge Cases

- **Division by zero**: `divide` and `modulo` raise `ZeroDivisionError` when the divisor is `0`.
- **Negative square root**: `sqrt` raises `ValueError` for negative inputs.

### Running Tests

```bash
python -m pytest tests/
```

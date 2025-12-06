class EquationParsingError(Exception):
    """Raised when the input string format is invalid."""
    pass

class MathSingularMatrixError(Exception):
    """Raised when the matrix cannot be solved (division by zero)."""
    pass
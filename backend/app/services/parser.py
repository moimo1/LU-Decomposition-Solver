import re
from app.utils.exceptions import EquationParsingError

def parse_single_equation(eq):
    eq = eq.strip()
    if "=" not in eq:
        raise EquationParsingError(f"Invalid equation format (missing '='): '{eq}'")

    left, right = eq.split("=")
    
    if not right.strip():
        raise EquationParsingError(f"Missing value on right side of '=' in: '{eq}'")
        
    try:
        right_val = float(right.strip())
    except ValueError:
        raise EquationParsingError(f"Value on right side is not a number: '{right.strip()}'")

    terms = re.findall(r'([+-]?\s*\d*\.?\d*)\s*([a-zA-Z])', left)
    coeffs = {}

    for term, var in terms:
        term = term.replace(" ", "")
        
        if term in ["+", ""]:
            num = 1.0
        elif term == "-":
            num = -1.0
        else:
            try:
                num = float(term)
            except ValueError:
                num = 1.0
        
        coeffs[var] = coeffs.get(var, 0) + num

    return coeffs, right_val

def build_matrices(equations):
    vars_set = set()
    parsed_data = []

    for eq in equations:
        if not eq.strip(): 
            continue
        coeffs, val = parse_single_equation(eq)
        parsed_data.append((coeffs, val))
        vars_set.update(coeffs.keys())

    vars_list = sorted(list(vars_set))
    n = len(vars_list)
    m = len(parsed_data)

    if n != m:
        raise EquationParsingError(f"System is not square. Found {n} variables ({vars_list}) but {m} equations.")

    A = [] # coefficients
    B = [] # constants

    for coeffs, val in parsed_data:
        row = [coeffs.get(v, 0.0) for v in vars_list]
        A.append(row)
        B.append(val)

    return A, B, vars_list
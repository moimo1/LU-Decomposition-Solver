from app.utils.exceptions import MathSingularMatrixError

def decompose_matrix(A, n):
    L = [[0.0] * n for _ in range(n)]
    U = [[0.0] * n for _ in range(n)]

    for i in range(n):
        # calculate upper triangular U 
        for k in range(i, n):
            sum_val = sum(L[i][j] * U[j][k] for j in range(i))
            U[i][k] = A[i][k] - sum_val

        # calculate lower triangular L 
        L[i][i] = 1.0
        for k in range(i + 1, n):
            sum_val = sum(L[k][j] * U[j][i] for j in range(i))
            
            if U[i][i] == 0:
                raise MathSingularMatrixError("Zero pivot encountered in LU Decomposition. Matrix is singular.")
                
            L[k][i] = (A[k][i] - sum_val) / U[i][i]

    return L, U

def forward_substitution(L, B, n):
    y = [0.0] * n

    for i in range(n):
        sum_val = sum(L[i][j] * y[j] for j in range(i))
        y[i] = B[i] - sum_val

    return y

def backward_substitution(U, y, n):
    x = [0.0] * n

    for i in reversed(range(n)):
        sum_val = sum(U[i][j] * x[j] for j in range(i + 1, n))
        
        if U[i][i] == 0:
            raise MathSingularMatrixError("Zero pivot in Backward Substitution. Matrix is singular.")
            
        x[i] = (y[i] - sum_val) / U[i][i]

    return x

def _fmt_number(num):
    return f"{num:.6g}"

def _format_equation_row(coeffs, vars_list, rhs):
    terms = []
    for coeff, var in zip(coeffs, vars_list):
        if abs(coeff) < 1e-10:
            continue
        sign = "-" if coeff < 0 else "+"
        magnitude = abs(coeff)
        if not terms:
            lead = "-" if coeff < 0 else ""
            coeff_str = "" if abs(magnitude - 1.0) < 1e-10 else _fmt_number(magnitude)
            terms.append(f"{lead}{coeff_str}{var}")
        else:
            coeff_str = "" if abs(magnitude - 1.0) < 1e-10 else _fmt_number(magnitude)
            terms.append(f" {sign} {coeff_str}{var}")
    if not terms:
        terms.append("0")
    return "".join(terms) + f" = {_fmt_number(rhs)}"

def _build_manual_steps(A, B, L, U, y, x, vars_list):
    n = len(vars_list)
    steps = []

    # Original system
    steps.append("Original system (as entered):")
    for idx, (row, rhs) in enumerate(zip(A, B)):
        steps.append(f"Eq {idx + 1}: {_format_equation_row(row, vars_list, rhs)}")

    # Upper triangular view
    steps.append("After elimination (upper-triangular system Ux = y):")
    for idx, row in enumerate(U):
        steps.append(f"U-row {idx + 1}: {_format_equation_row(row, vars_list, y[idx])}")

    # Manual backward solve narrative
    steps.append("Solve from bottom to top (manual back-substitution):")
    for i in reversed(range(n)):
        var = vars_list[i]
        diag = U[i][i]
        known_terms = []
        for j in range(i + 1, n):
            if abs(U[i][j]) < 1e-10:
                continue
            known_terms.append(f"{_fmt_number(U[i][j])}·{vars_list[j]}({_fmt_number(x[j])})")
        known_expr = " + ".join(known_terms) if known_terms else "0"
        steps.append(
            f"From row {i + 1}: {_fmt_number(diag)}·{var} + ({known_expr}) = {_fmt_number(y[i])}"
        )
        numerator = y[i] - sum(U[i][j] * x[j] for j in range(i + 1, n))
        steps.append(
            f"Solve for {var}: ({_fmt_number(y[i])} - {known_expr}) / {_fmt_number(diag)} = {_fmt_number(x[i])}"
        )
        steps.append(f"So {var} = {_fmt_number(x[i])}")

    steps.append("Solution (ordered by variables): " + ", ".join(f"{v} = {_fmt_number(val)}" for v, val in zip(vars_list, x)))
    return steps

def solve_linear_system(A, B, vars_list=None):
    """Facade function to orchestrate the solving process."""
    n = len(A)
    if vars_list is None:
        vars_list = [f"x{i+1}" for i in range(n)]
    
    L, U = decompose_matrix(A, n)
    y = forward_substitution(L, B, n)
    x = backward_substitution(U, y, n)

    manual_steps = _build_manual_steps(A, B, L, U, y, x, vars_list)
    
    return {
        "L": L,
        "U": U,
        "y": y,
        "x": x,
        "steps": manual_steps
    }
from app.utils.exceptions import MathSingularMatrixError

def decompose_matrix(A, n):
    L = [[0.0] * n for _ in range(n)]
    U = [[0.0] * n for _ in range(n)]
    steps = [] 

    steps.append("LU Decomposition")

    for i in range(n):
        # calculate upper triangular U 
        for k in range(i, n):
            sum_val = sum(L[i][j] * U[j][k] for j in range(i))
            U[i][k] = A[i][k] - sum_val
            steps.append(f"Calculating U[{i}][{k}]: A[{i}][{k}] - Sum(L*U) = {U[i][k]:.4f}")

        # calculate lower triangular L 
        L[i][i] = 1.0
        for k in range(i + 1, n):
            sum_val = sum(L[k][j] * U[j][i] for j in range(i))
            
            if U[i][i] == 0:
                raise MathSingularMatrixError("Zero pivot encountered in LU Decomposition. Matrix is singular.")
                
            L[k][i] = (A[k][i] - sum_val) / U[i][i]
            steps.append(f"Calculating L[{k}][{i}]: (A[{k}][{i}] - Sum(L*U)) / U[{i}][{i}] = {L[k][i]:.4f}")

    return L, U, steps

def forward_substitution(L, B, n):
    y = [0.0] * n
    steps = []
    steps.append("Forward Substitution (Ly = B)")

    for i in range(n):
        sum_val = sum(L[i][j] * y[j] for j in range(i))
        y[i] = B[i] - sum_val
        steps.append(f"y[{i}] = B[{i}] - Sum(L*y) = {B[i]} - {sum_val:.4f} = {y[i]:.4f}")

    return y, steps

def backward_substitution(U, y, n):
    x = [0.0] * n
    steps = []
    steps.append("Backward Substitution (Ux = y)")

    for i in reversed(range(n)):
        sum_val = sum(U[i][j] * x[j] for j in range(i + 1, n))
        
        if U[i][i] == 0:
            raise MathSingularMatrixError("Zero pivot in Backward Substitution. Matrix is singular.")
            
        x[i] = (y[i] - sum_val) / U[i][i]
        steps.append(f"x[{i}] = (y[{i}] - Sum(U*x)) / U[{i}][{i}] = {x[i]:.4f}")

    return x, steps

def solve_linear_system(A, B):
    """Facade function to orchestrate the solving process."""
    n = len(A)
    
    L, U, step_log_1 = decompose_matrix(A, n)
    y, step_log_2 = forward_substitution(L, B, n)
    x, step_log_3 = backward_substitution(U, y, n)
    
    full_steps = step_log_1 + step_log_2 + step_log_3
    
    return {
        "L": L,
        "U": U,
        "y": y,
        "x": x,
        "steps": full_steps
    }
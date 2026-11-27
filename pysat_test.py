from pysat.formula import IDPool
from pysat.solvers import Glucose3

# Create a solver instance based on Glucose
with Glucose3() as solver:
    vp = IDPool(start_from=1)

    X1 = vp.id("x₁")
    X2 = vp.id("x₂")
    X3 = vp.id("x₃")

    # Add the CNF clauses
    solver.add_clause([X1, X2])
    solver.add_clause([X1, -X2])
    solver.add_clause([-X1, X2])
    solver.add_clause([-X1, -X2, -X3])

    # Solve the formula
    is_sat = solver.solve()

    print("Is the formula satisfiable?", is_sat)
    if is_sat:
        solved = solver.get_model()
        if solved:
            solved = [(vp.obj(abs(id)), id > 0) for id in solved]
            solution_str = ", ".join(f"{var}={val}" for var, val in solved)
            print(
                "Found satisfying assignment:",
                solution_str,
            )

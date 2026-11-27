from enum import Enum
from pysat.formula import IDPool
from pysat.solvers import Glucose3


# Businesses!
class Business(Enum):
    AMAZONIAN = "Amazonian Logistics"
    GOOGLEPLEX = "Googleplex Cinema"
    OPENAH = "OpenAH Dentist"
    WITTER = "Witter HQ"
    FACE = "Face Bookshop"


# Bands!
class Band(Enum):
    A = "A"
    B = "B"
    C = "C"


# TODO: Close businesses


# Create a solver instance based on Glucose
with Glucose3() as solver:
    vp = IDPool()

    # Each business must have at least one frequency band
    RULE_1 = [(bus, band) for band in Band for bus in Business]
    solver.add_clause([vp.id(pair) for pair in RULE_1])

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

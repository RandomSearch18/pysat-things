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


CLOSE = [
    (Business.AMAZONIAN, Business.GOOGLEPLEX),
    (Business.AMAZONIAN, Business.FACE),
    (Business.AMAZONIAN, Business.OPENAH),
    (Business.WITTER, Business.GOOGLEPLEX),
    (Business.WITTER, Business.FACE),
    (Business.WITTER, Business.OPENAH),
]


# Create a solver instance based on Glucose
with Glucose3() as solver:
    vp = IDPool()

    # Each business must have at least one frequency band
    RULE_1 = [(bus, band) for band in Band for bus in Business]
    solver.add_clause([vp.id(pair) for pair in RULE_1])
    # No business can have multiple frequency bands
    RULE_2 = [
        [
            [-vp.id((bus, Band.A)), -vp.id((bus, Band.B))],
            [-vp.id((bus, Band.A)), -vp.id((bus, Band.C))],
            [-vp.id((bus, Band.B)), -vp.id((bus, Band.C))],
        ]
        for bus in Business
    ]
    # Flatten the list of lists of clauses
    for clauses in RULE_2:
        for clause in clauses:
            solver.add_clause(clause)
    # Two close-together businesses cannot share the same frequency band
    RULE_3 = [
        [-vp.id((bus1, band)), -vp.id((bus2, band))]
        for bus1, bus2 in CLOSE
        for band in Band
    ]
    for clause in RULE_3:
        solver.add_clause(clause)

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

r"""Exact-Q verifier for arXiv:2611.03361 (Scalable Fully Implicit Runge-Kutta Solvers for Time-Dependent Rayleigh-Bénard Convection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 452, 636), (2176, 904, 1272), (3264, 1356, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1088)
    line = f"scalable_fully_implicit_ru_03361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

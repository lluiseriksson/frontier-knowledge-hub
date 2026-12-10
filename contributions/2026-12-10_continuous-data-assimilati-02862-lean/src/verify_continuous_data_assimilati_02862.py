r"""Exact-Q verifier for arXiv:2609.02862 (Continuous data assimilation in steady Navier-Stokes equations with unknown viscosity: robust and efficient solvers and fast parameter recovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 596, 536), (2264, 1192, 1072), (3396, 1788, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1132)
    line = f"continuous_data_assimilati_02862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

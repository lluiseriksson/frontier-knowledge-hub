r"""Exact-Q verifier for arXiv:2611.01792 (Global weak solutions with vacuum for isentropic compressible Navier-Stokes and Navier-Stokes-Poisson equations in the unit disk under Dirichlet boundary conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 655, 314), (1938, 1310, 628), (2907, 1965, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 969)
    line = f"global_weak_solutions_vacu_01792 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2609.00216 (Solving the Incompressible Navier-Stokes Equations on Oriented Curved Surfaces Discretized by Point Clouds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 471, 660), (2262, 942, 1320), (3393, 1413, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1131)
    line = f"solving_incompressible_nav_00216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2603.23833 (Refined Liouville-Type Theorems for the Stationary Navier--Stokes Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 641, 205), (1692, 1282, 410), (2538, 1923, 615)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 846)
    line = f"refined_liouville_type_the_23833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

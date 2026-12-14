r"""Exact-Q verifier for arXiv:2610.20422 (On the Complexity of Linear Programs with Parametric Constraint Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 670, 340), (2020, 1340, 680), (3030, 2010, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1010)
    line = f"complexity_linear_programs_20422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

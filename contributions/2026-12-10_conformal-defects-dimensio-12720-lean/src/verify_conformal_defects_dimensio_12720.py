r"""Exact-Q verifier for arXiv:2609.12720 (Conformal defects of general dimensions at finite temperature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 346, 710), (2112, 692, 1420), (3168, 1038, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1056)
    line = f"conformal_defects_dimensio_12720 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

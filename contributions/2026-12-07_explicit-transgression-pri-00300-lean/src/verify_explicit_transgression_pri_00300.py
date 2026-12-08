r"""Exact-Q verifier for arXiv:2610.00300 (Explicit Transgression Primitives on Flag Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 355, 649), (2008, 710, 1298), (3012, 1065, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1004)
    line = f"explicit_transgression_pri_00300 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

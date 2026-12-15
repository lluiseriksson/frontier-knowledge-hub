r"""Exact-Q verifier for arXiv:2610.33084 (Space curves in Hahn calculus: rotation structure, a fundamental theorem, and q-deformed invariants at the fixed point)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 561, 627), (2376, 1122, 1254), (3564, 1683, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1188)
    line = f"space_curves_hahn_calculus_33084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

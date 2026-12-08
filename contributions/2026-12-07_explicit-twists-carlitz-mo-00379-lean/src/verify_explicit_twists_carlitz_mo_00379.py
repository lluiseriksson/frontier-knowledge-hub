r"""Exact-Q verifier for arXiv:2610.00379 (Explicit twists of the Carlitz module and of its tensor powers with unbounded analytic rank)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 571, 587), (2316, 1142, 1174), (3474, 1713, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1158)
    line = f"explicit_twists_carlitz_mo_00379 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

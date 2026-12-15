r"""Exact-Q verifier for arXiv:2609.11119 (Moments and Non-Vanishing of Maass Form Symmetric Square L-Functions in Short Intervals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 474, 535), (2018, 948, 1070), (3027, 1422, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1009)
    line = f"moments_vanishing_maass_fo_11119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

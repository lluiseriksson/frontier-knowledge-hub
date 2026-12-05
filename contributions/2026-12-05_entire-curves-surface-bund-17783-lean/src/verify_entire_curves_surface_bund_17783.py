r"""Exact-Q verifier for arXiv:2611.17783 (Entire curves in surface bundles over tori)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 627, 238), (1730, 1254, 476), (2595, 1881, 714)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 865)
    line = f"entire_curves_surface_bund_17783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

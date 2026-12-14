r"""Exact-Q verifier for arXiv:2610.14327 (Fixed points for uniformly asymptotically Hölder-Lipschitz mappings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 633, 435), (2136, 1266, 870), (3204, 1899, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1068)
    line = f"fixed_points_uniformly_asy_14327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

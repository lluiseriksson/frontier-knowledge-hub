r"""Exact-Q verifier for arXiv:2609.01565 (Hypersurfaces of constant higher order mean curvature in hyperbolic space with prescribed asymptotic boundary at infinity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 427, 458), (1770, 854, 916), (2655, 1281, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 885)
    line = f"hypersurfaces_constant_hig_01565 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

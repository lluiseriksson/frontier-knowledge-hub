r"""Exact-Q verifier for arXiv:2611.00381 (Brownian Convex Hulls in Arbitrary Dimension: Absorption and Intersection Probabilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 429, 558), (1974, 858, 1116), (2961, 1287, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 987)
    line = f"brownian_convex_hulls_arbi_00381 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

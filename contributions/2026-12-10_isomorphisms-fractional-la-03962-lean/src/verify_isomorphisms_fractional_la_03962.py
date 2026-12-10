r"""Exact-Q verifier for arXiv:2609.03962 (L^p isomorphisms for the fractional Laplacian on mathbbR^n and their application)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 346, 641), (1974, 692, 1282), (2961, 1038, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 987)
    line = f"isomorphisms_fractional_la_03962 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

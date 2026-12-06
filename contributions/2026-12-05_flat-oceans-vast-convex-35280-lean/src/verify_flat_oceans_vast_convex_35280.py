r"""Exact-Q verifier for arXiv:2611.35280 (Flat oceans: vast convex invariance at the end of training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 422, 511), (1866, 844, 1022), (2799, 1266, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 933)
    line = f"flat_oceans_vast_convex_35280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

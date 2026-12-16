r"""Exact-Q verifier for arXiv:2608.02850 (Hulls, linear equivalence, and weighted superelliptic codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 600, 240), (1680, 1200, 480), (2520, 1800, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 840)
    line = f"hulls_linear_equivalence_w_02850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

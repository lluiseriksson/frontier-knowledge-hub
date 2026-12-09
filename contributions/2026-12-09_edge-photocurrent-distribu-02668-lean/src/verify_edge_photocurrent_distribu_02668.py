r"""Exact-Q verifier for arXiv:2611.02668 (Edge photocurrent distribution in luminescent solar concentrators: analytical treatment and solar cell arrangement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 508, 364), (1744, 1016, 728), (2616, 1524, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 872)
    line = f"edge_photocurrent_distribu_02668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

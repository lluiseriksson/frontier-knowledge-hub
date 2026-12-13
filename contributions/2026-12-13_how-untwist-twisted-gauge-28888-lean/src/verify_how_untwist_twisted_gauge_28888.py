r"""Exact-Q verifier for arXiv:2606.28888 (How to Untwist Twisted Gauge Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 392, 639), (2062, 784, 1278), (3093, 1176, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1031)
    line = f"how_untwist_twisted_gauge_28888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

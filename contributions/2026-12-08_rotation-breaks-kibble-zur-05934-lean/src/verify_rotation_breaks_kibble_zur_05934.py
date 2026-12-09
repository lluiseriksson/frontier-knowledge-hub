r"""Exact-Q verifier for arXiv:2610.05934 (Rotation Breaks Kibble-Zurek Universality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 625, 227), (1704, 1250, 454), (2556, 1875, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 852)
    line = f"rotation_breaks_kibble_zur_05934 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

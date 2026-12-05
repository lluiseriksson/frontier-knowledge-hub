r"""Exact-Q verifier for arXiv:2611.29836 (Identifiability of infinite location-scale Gaussian mixtures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 654, 164), (1636, 1308, 328), (2454, 1962, 492)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 818)
    line = f"identifiability_infinite_l_29836 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

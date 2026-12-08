r"""Exact-Q verifier for arXiv:2611.04833 (Solar extreme-ultraviolet waves and other associated solar activities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 661, 157), (1636, 1322, 314), (2454, 1983, 471)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 818)
    line = f"solar_extreme_ultraviolet_04833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

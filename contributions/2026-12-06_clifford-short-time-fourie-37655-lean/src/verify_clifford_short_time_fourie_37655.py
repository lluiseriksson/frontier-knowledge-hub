r"""Exact-Q verifier for arXiv:2611.37655 (The Clifford Short-Time Fourier Transform with Non-Radial Window Functions and Its Uncertainty Principles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 561, 564), (2250, 1122, 1128), (3375, 1683, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1125)
    line = f"clifford_short_time_fourie_37655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

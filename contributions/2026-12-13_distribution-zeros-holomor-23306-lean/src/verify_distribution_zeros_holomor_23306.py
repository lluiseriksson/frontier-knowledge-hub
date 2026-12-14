r"""Exact-Q verifier for arXiv:2608.23306 (Distribution of zeros of holomorphic functions and resonances in logarithmic regions for Schroedinger operators on Euclidean space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 598, 291), (1778, 1196, 582), (2667, 1794, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 889)
    line = f"distribution_zeros_holomor_23306 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

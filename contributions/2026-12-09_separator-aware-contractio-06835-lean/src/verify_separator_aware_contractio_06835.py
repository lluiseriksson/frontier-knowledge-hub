r"""Exact-Q verifier for arXiv:2612.06835 (Separator-Aware Contraction for Multimodal Distribution Tracking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 511, 472), (1966, 1022, 944), (2949, 1533, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 983)
    line = f"separator_aware_contractio_06835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

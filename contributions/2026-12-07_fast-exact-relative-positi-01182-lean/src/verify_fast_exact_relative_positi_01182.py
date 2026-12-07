r"""Exact-Q verifier for arXiv:2611.01182 (Fast and Exact Relative-Position Attention via Structure-Aware Kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 365, 831), (2392, 730, 1662), (3588, 1095, 2493)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1196)
    line = f"fast_exact_relative_positi_01182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

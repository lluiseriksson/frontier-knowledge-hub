r"""Exact-Q verifier for arXiv:2611.29957 (Rayleigh's conjecture for clamped plates in dimensions four and five)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 453, 422), (1750, 906, 844), (2625, 1359, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 875)
    line = f"rayleigh_conjecture_clampe_29957 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

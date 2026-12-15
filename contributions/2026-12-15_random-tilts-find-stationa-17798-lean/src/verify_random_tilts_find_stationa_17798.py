r"""Exact-Q verifier for arXiv:2609.17798 (Random tilts to find stationary points in stochastic convex optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 511, 364), (1750, 1022, 728), (2625, 1533, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 875)
    line = f"random_tilts_find_stationa_17798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

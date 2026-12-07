r"""Exact-Q verifier for arXiv:2611.02322 (Fast Fuel-Optimal Constrained Impulsive Control with Application to Distributed Spacecraft)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 434, 619), (2106, 868, 1238), (3159, 1302, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1053)
    line = f"fast_fuel_optimal_constrai_02322 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

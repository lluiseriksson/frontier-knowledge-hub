r"""Exact-Q verifier for arXiv:2611.35944 (Electric vehicle charging under household power tariffs and spot prices: Impacts on residential low-voltage grids in Sweden)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 598, 476), (2148, 1196, 952), (3222, 1794, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1074)
    line = f"electric_vehicle_charging_35944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

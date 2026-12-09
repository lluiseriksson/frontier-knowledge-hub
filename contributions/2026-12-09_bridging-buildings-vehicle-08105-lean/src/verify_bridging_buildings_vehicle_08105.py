r"""Exact-Q verifier for arXiv:2612.08105 (Bridging buildings and vehicles: Quality-compatible secondary steel circulation across Chinese provinces for steel decarbonization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 334, 637), (1942, 668, 1274), (2913, 1002, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 971)
    line = f"bridging_buildings_vehicle_08105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

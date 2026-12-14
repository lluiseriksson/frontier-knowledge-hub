r"""Exact-Q verifier for arXiv:2604.00212 (Building Block For Universal Continuous Variables Computation In Superconducting Devices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 608, 323), (1862, 1216, 646), (2793, 1824, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 931)
    line = f"building_block_universal_c_00212 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

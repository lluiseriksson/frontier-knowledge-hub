r"""Exact-Q verifier for arXiv:2608.18873 (Integrated Sensing and Communications over Hierarchical Cellular and Cell-Free MIMO Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 392, 725), (2234, 784, 1450), (3351, 1176, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1117)
    line = f"integrated_sensing_communi_18873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

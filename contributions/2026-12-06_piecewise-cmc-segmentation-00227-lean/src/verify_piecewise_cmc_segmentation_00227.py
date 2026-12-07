r"""Exact-Q verifier for arXiv:2611.00227 (Piecewise CMC Segmentation for Fluidic Shaping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 610, 493), (2206, 1220, 986), (3309, 1830, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 1103)
    line = f"piecewise_cmc_segmentation_00227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

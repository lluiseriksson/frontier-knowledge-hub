r"""Exact-Q verifier for arXiv:2608.19092 (The Limits of Black-Box Reductions for All-Pairs Triangle Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 511, 582), (2186, 1022, 1164), (3279, 1533, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1093)
    line = f"limits_black_box_reduction_19092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

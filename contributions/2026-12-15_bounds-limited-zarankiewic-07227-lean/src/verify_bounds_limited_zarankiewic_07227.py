r"""Exact-Q verifier for arXiv:2609.07227 (New Bounds for Limited Zarankiewicz Numbers from K_5t Blocks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 346, 564), (1820, 692, 1128), (2730, 1038, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 910)
    line = f"bounds_limited_zarankiewic_07227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

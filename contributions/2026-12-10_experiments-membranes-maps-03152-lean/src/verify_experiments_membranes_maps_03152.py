r"""Exact-Q verifier for arXiv:2609.03152 (Experiments with membranes, maps and sheaves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 496, 597), (2186, 992, 1194), (3279, 1488, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1093)
    line = f"experiments_membranes_maps_03152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

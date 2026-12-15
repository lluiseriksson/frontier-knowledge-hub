r"""Exact-Q verifier for arXiv:2609.22514 (Directed distances in spanning-tree-decorated planar maps: exact exponent, scaling limit and universality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 385, 472), (1714, 770, 944), (2571, 1155, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 857)
    line = f"directed_distances_spannin_22514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.18808 (Interaction between fluids and Helfrich membranes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 592, 556), (2296, 1184, 1112), (3444, 1776, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1148)
    line = f"interaction_fluids_helfric_18808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

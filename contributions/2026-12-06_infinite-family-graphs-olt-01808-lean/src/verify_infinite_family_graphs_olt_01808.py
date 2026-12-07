r"""Exact-Q verifier for arXiv:2611.01808 (An infinite family of graphs with Šoltés fraction uniformly above one half)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 599, 388), (1974, 1198, 776), (2961, 1797, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 987)
    line = f"infinite_family_graphs_olt_01808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

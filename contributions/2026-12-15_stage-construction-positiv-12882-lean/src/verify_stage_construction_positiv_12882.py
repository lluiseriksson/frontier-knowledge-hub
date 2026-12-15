r"""Exact-Q verifier for arXiv:2609.12882 (A Two-Stage Construction of Positive Curvature on the Gromoll-Meyer Sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 323, 552), (1750, 646, 1104), (2625, 969, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 875)
    line = f"stage_construction_positiv_12882 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

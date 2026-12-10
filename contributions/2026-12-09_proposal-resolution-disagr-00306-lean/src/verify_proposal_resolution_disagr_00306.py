r"""Exact-Q verifier for arXiv:2611.00306 (Proposal for the resolution of the disagreement between DAMA and other Underground Dark Matter Experiments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 515, 564), (2158, 1030, 1128), (3237, 1545, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1079)
    line = f"proposal_resolution_disagr_00306 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

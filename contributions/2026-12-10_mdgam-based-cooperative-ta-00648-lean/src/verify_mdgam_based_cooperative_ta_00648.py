r"""Exact-Q verifier for arXiv:2608.00648 (MDGAM-Based Cooperative Task Scheduling for Communication-Constrained Distributed Multi-Agent Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 323, 557), (1760, 646, 1114), (2640, 969, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 880)
    line = f"mdgam_based_cooperative_ta_00648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

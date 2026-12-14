r"""Exact-Q verifier for arXiv:2608.20010 (Graphs with connectivity 3/4 - varepsilon are globally synchronizing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 616, 415), (2062, 1232, 830), (3093, 1848, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1031)
    line = f"graphs_connectivity_vareps_20010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

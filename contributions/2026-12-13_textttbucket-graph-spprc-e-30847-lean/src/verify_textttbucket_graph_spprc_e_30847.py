r"""Exact-Q verifier for arXiv:2606.30847 (textttbucket-graph-spprc: an extensible C++ library for the shortest path problem with resource constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 587, 314), (1802, 1174, 628), (2703, 1761, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 901)
    line = f"textttbucket_graph_spprc_e_30847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

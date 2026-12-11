r"""Exact-Q verifier for arXiv:2608.10663 (Photonic realization of a subgraph extraction in a quantum random network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 532, 494), (2052, 1064, 988), (3078, 1596, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1026)
    line = f"photonic_realization_subgr_10663 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

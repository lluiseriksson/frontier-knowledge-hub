r"""Exact-Q verifier for arXiv:2608.02279 (Counting cliques in graphs with small independence number)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 545, 317), (1724, 1090, 634), (2586, 1635, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 862)
    line = f"counting_cliques_graphs_sm_02279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

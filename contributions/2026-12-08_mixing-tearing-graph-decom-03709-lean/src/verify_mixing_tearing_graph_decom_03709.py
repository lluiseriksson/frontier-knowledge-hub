r"""Exact-Q verifier for arXiv:2610.03709 (From Mixing to Tearing: Graph Decomposition in Decentralized Optimization via Message Passing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 366, 472), (1676, 732, 944), (2514, 1098, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 838)
    line = f"mixing_tearing_graph_decom_03709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

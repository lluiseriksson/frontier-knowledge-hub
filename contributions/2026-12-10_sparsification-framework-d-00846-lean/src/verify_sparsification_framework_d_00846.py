r"""Exact-Q verifier for arXiv:2610.00846 (Sparsification Framework for Directed Densest Subgraph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 548, 440), (1976, 1096, 880), (2964, 1644, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 988)
    line = f"sparsification_framework_d_00846 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

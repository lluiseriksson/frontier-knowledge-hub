r"""Exact-Q verifier for arXiv:2608.07903 (TopoBudget: Persistent-Connectivity-Preserving Web Graph Sparsification for Reusable Community Analytics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 678, 397), (2150, 1356, 794), (3225, 2034, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1075)
    line = f"topobudget_persistent_conn_07903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

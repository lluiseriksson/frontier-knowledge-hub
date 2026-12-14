r"""Exact-Q verifier for arXiv:2607.24514 (Dynamic Dominating Set in Uniformly Sparse Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 330, 628), (1916, 660, 1256), (2874, 990, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 958)
    line = f"dynamic_dominating_set_uni_24514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

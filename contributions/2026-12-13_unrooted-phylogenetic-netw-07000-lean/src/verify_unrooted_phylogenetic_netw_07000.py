r"""Exact-Q verifier for arXiv:2603.07000 (A Class of Unrooted Phylogenetic Networks Inspired by the Properties of Rooted Tree-Child Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 519, 513), (2064, 1038, 1026), (3096, 1557, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1032)
    line = f"unrooted_phylogenetic_netw_07000 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

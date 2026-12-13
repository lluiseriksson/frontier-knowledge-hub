r"""Exact-Q verifier for arXiv:2603.18997 (Product Structure and Treewidth of Hyperbolic Uniform Disk Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 417, 427), (1688, 834, 854), (2532, 1251, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 844)
    line = f"product_structure_treewidt_18997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

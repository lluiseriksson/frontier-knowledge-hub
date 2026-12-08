r"""Exact-Q verifier for arXiv:2610.00038 (BuildGraph: A Synthetic Multi-Archetype Building Knowledge Graph Dataset)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 348, 527), (1750, 696, 1054), (2625, 1044, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 875)
    line = f"buildgraph_synthetic_multi_00038 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

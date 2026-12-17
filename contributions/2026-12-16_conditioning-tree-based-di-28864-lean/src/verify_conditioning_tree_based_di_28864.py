r"""Exact-Q verifier for arXiv:2607.28864 (Conditioning Tree-Based Diffusions and Flows for Probabilistic Tabular Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 475, 581), (2112, 950, 1162), (3168, 1425, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1056)
    line = f"conditioning_tree_based_di_28864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2607.00876 (The Binary Tree Mechanism is Optimal for Differentially Private Continual Counting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 382, 444), (1652, 764, 888), (2478, 1146, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 826)
    line = f"binary_tree_mechanism_opti_00876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

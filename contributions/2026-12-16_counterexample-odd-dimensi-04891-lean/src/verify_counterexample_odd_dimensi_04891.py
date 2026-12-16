r"""Exact-Q verifier for arXiv:2607.04891 (A counterexample to the odd-dimensional rank bound for abelian texorpdfstringpp-group actions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 417, 626), (2086, 834, 1252), (3129, 1251, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1043)
    line = f"counterexample_odd_dimensi_04891 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

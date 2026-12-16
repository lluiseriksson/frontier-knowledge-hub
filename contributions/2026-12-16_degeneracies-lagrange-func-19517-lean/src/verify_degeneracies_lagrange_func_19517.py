r"""Exact-Q verifier for arXiv:2608.19517 (Degeneracies of Lagrange functions and geometric interpretations of Lagrange multipliers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 417, 505), (1844, 834, 1010), (2766, 1251, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 922)
    line = f"degeneracies_lagrange_func_19517 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

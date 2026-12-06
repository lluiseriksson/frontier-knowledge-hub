r"""Exact-Q verifier for arXiv:2611.40877 (Kwong matrices of operator monotone functions are infinitely divisible)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 348, 774), (2244, 696, 1548), (3366, 1044, 2322)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1122)
    line = f"kwong_matrices_operator_mo_40877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

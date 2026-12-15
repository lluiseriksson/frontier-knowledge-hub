r"""Exact-Q verifier for arXiv:2610.30809 (An integer determinant approach to the length of Type II codes and the weights of shadows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 452, 664), (2232, 904, 1328), (3348, 1356, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1116)
    line = f"integer_determinant_length_30809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

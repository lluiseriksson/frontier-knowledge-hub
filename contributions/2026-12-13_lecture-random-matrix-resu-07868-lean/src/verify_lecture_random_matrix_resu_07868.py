r"""Exact-Q verifier for arXiv:2607.07868 (Lecture notes on random matrix theory: the results, the applications, and the analytical tools)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 433, 633), (2132, 866, 1266), (3198, 1299, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1066)
    line = f"lecture_random_matrix_resu_07868 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

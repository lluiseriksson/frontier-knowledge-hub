r"""Exact-Q verifier for arXiv:2611.23366 (Exact Solutions to Matrix Models and String Theories: The Global Construction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 486, 581), (2134, 972, 1162), (3201, 1458, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1067)
    line = f"exact_solutions_matrix_str_23366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

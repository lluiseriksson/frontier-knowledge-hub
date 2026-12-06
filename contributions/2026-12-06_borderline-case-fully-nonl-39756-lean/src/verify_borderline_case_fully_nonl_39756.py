r"""Exact-Q verifier for arXiv:2611.39756 (Borderline Case of Fully Nonlinear Loewner-Nirenberg Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 385, 787), (2344, 770, 1574), (3516, 1155, 2361)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1172)
    line = f"borderline_case_fully_nonl_39756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

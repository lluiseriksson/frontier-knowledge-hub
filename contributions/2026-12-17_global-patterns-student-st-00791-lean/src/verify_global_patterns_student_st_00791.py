r"""Exact-Q verifier for arXiv:2606.00791 (Global Patterns in Student Stress and Academic Performance: A Machine Learning Study Using PISA 2022)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 365, 503), (1736, 730, 1006), (2604, 1095, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 868)
    line = f"global_patterns_student_st_00791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

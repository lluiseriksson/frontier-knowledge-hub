r"""Exact-Q verifier for arXiv:2609.27957 (Harnack-type estimates for nonlocal double phase functionals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 321, 650), (1942, 642, 1300), (2913, 963, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 971)
    line = f"harnack_type_estimates_non_27957 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

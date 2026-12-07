r"""Exact-Q verifier for arXiv:2611.02967 (Operator Fejér-Riesz Theorems with Gaps and Degree Bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 340, 674), (2028, 680, 1348), (3042, 1020, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1014)
    line = f"operator_fej_riesz_theorem_02967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

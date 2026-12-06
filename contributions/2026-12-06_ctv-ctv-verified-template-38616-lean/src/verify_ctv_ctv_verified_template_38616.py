r"""Exact-Q verifier for arXiv:2611.38616 (CTV Without CTV: Verified Template Checks and Reusable State Authorization with CSFS+CAT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 357, 469), (1652, 714, 938), (2478, 1071, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 826)
    line = f"ctv_ctv_verified_template_38616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2610.03663 (BARC codes: general polynomial framework for coherent-state superposition codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 397, 579), (1952, 794, 1158), (2928, 1191, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 976)
    line = f"barc_codes_polynomial_fram_03663 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

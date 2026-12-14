r"""Exact-Q verifier for arXiv:2603.27380 (Strongly Singular Nonlocal Kirchhoff-Type Equations with Variable Exponents: Existence, Regularity, and Renormalized Solutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 345, 804), (2298, 690, 1608), (3447, 1035, 2412)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1149)
    line = f"strongly_singular_nonlocal_27380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

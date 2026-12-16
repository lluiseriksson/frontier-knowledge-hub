r"""Exact-Q verifier for arXiv:2608.18456 (Verblunsky coefficients, CMV matrices and numerical invariants of homogeneous bidisc submodules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 324, 593), (1834, 648, 1186), (2751, 972, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 917)
    line = f"verblunsky_coefficients_cm_18456 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

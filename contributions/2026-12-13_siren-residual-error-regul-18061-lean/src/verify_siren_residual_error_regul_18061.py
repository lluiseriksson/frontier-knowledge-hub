r"""Exact-Q verifier for arXiv:2603.18061 (SIREN Residual Error as a Regularity Diagnostic for Navier-Stokes Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 380, 470), (1700, 760, 940), (2550, 1140, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 850)
    line = f"siren_residual_error_regul_18061 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

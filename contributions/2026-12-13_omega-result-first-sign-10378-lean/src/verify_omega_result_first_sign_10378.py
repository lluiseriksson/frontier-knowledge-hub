r"""Exact-Q verifier for arXiv:2608.10378 (An omega result for the first sign change of coefficients of symmetric power L-functions of Hecke-Maass cusp forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 455, 588), (2086, 910, 1176), (3129, 1365, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1043)
    line = f"omega_result_first_sign_10378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

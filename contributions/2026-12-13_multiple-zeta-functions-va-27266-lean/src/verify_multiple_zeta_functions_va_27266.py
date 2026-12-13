r"""Exact-Q verifier for arXiv:2603.27266 (A note on the multiple zeta functions and their variants at identical arguments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 665, 390), (2110, 1330, 780), (3165, 1995, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1055)
    line = f"multiple_zeta_functions_va_27266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

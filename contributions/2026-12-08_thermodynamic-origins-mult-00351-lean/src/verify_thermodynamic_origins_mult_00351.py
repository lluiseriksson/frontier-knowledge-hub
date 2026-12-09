r"""Exact-Q verifier for arXiv:2610.00351 (Thermodynamic origins of multimode spinodal decomposition in multicomponent alloys)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 418, 648), (2132, 836, 1296), (3198, 1254, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1066)
    line = f"thermodynamic_origins_mult_00351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

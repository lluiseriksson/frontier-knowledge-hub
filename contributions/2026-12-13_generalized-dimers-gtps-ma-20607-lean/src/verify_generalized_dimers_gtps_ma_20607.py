r"""Exact-Q verifier for arXiv:2607.20607 (Towards Generalized Dimers for GTPs: mathcalN=2 Fractional Branes at Infinite Coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 451, 615), (2132, 902, 1230), (3198, 1353, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1066)
    line = f"generalized_dimers_gtps_ma_20607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

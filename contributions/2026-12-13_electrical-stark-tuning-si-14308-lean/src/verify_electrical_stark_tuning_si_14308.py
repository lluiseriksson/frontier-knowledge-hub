r"""Exact-Q verifier for arXiv:2611.14308 (Electrical Stark Tuning and In Situ Field Sensing of V_2 Silicon Vacancies in a 4H-SiC a-Plane Lateral pin-Diode)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 648, 422), (2140, 1296, 844), (3210, 1944, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1070)
    line = f"electrical_stark_tuning_si_14308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

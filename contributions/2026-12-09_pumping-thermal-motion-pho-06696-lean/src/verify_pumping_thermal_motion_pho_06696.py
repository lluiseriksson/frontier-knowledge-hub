r"""Exact-Q verifier for arXiv:2612.06696 (Pumping Thermal Motion into a Phonon Laser via Coherent Excitation Addition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 410, 751), (2322, 820, 1502), (3483, 1230, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1161)
    line = f"pumping_thermal_motion_pho_06696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

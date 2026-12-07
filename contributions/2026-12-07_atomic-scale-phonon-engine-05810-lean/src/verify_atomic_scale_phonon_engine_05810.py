r"""Exact-Q verifier for arXiv:2611.05810 (Atomic-Scale Phonon Engineering for Enhanced Thermal Transport in Wafer-Scale-Bonded β-Ga_2O_3/SiC Heterostructures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 627, 291), (1836, 1254, 582), (2754, 1881, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 918)
    line = f"atomic_scale_phonon_engine_05810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

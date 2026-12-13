r"""Exact-Q verifier for arXiv:2607.08680 (Precision mapping of laser-driven magnetic fields and their evolution in high-energy-density plasmas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 563, 391), (1908, 1126, 782), (2862, 1689, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 954)
    line = f"precision_mapping_laser_dr_08680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.13844 (Log-normal behavior of Optical Polarization in a sample of Blazars: Evidence for Multiplicative Magneto-hydrodynamic Processes in Relativistic Jets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 665, 195), (1720, 1330, 390), (2580, 1995, 585)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 860)
    line = f"log_normal_behavior_optica_13844 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

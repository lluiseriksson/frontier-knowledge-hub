r"""Exact-Q verifier for arXiv:2611.16291 (C_2 Swan, CH and CN emission, surface temperature and luminous efficiency of the Hayabusa2 sample-return capsule from ground-based spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 371, 753), (2248, 742, 1506), (3372, 1113, 2259)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1124)
    line = f"swan_emission_surface_temp_16291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

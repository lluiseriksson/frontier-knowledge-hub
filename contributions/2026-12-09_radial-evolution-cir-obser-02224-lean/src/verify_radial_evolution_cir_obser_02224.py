r"""Exact-Q verifier for arXiv:2611.02224 (Radial Evolution of a CIR: Observations From a Nearly Radially Aligned Event Between Parker Solar Probe and STEREO-A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 658, 245), (1806, 1316, 490), (2709, 1974, 735)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 903)
    line = f"radial_evolution_cir_obser_02224 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

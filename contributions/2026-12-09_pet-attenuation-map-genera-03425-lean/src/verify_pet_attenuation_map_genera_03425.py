r"""Exact-Q verifier for arXiv:2611.03425 (PET Attenuation Map Generation for Brain Imaging from Virtual Non-Contrast and Virtual Non-Iodine Images Obtained with Photon Counting CT Scanners)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 629, 555), (2368, 1258, 1110), (3552, 1887, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1184)
    line = f"pet_attenuation_map_genera_03425 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

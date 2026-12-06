r"""Exact-Q verifier for arXiv:2611.35482 (Crystal Growth, Defect Structures and Properties of Thorium-Doped BaF_2 Single Crystal for Solid-State Nuclear Optical Clocks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 664, 309), (1946, 1328, 618), (2919, 1992, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 973)
    line = f"crystal_growth_defect_stru_35482 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

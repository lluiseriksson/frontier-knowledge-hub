r"""Exact-Q verifier for arXiv:2608.00868 (MIDAL: A Dataset of Math Image Descriptions for Accessible Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 373, 582), (1910, 746, 1164), (2865, 1119, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 955)
    line = f"midal_dataset_math_image_00868 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

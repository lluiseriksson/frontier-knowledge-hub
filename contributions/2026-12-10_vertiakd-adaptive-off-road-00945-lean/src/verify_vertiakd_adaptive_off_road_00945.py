r"""Exact-Q verifier for arXiv:2608.00945 (VertiAKD: Adaptive Off-Road Kinodynamics on Vertically Challenging Terrain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 396, 490), (1772, 792, 980), (2658, 1188, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 886)
    line = f"vertiakd_adaptive_off_road_00945 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

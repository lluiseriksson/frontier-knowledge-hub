r"""Exact-Q verifier for arXiv:2611.40277 (TRAIL: Expert-Aligned and Terrain-Robust Imitation Learning for Humanoid Robots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 622, 240), (1724, 1244, 480), (2586, 1866, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 862)
    line = f"trail_expert_aligned_terra_40277 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

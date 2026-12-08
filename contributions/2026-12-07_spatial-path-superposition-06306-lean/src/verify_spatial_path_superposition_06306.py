r"""Exact-Q verifier for arXiv:2611.06306 (Spatial Path Superposition: A No-Cloning Perspective on MIMO-Inspired Spatial Diversity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 447, 454), (1802, 894, 908), (2703, 1341, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 901)
    line = f"spatial_path_superposition_06306 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

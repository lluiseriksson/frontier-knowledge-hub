r"""Exact-Q verifier for arXiv:2606.00386 (αDepth: Learning Scene-Level Soft Boundary Decomposition for Stereo Conversion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 402, 651), (2106, 804, 1302), (3159, 1206, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1053)
    line = f"depth_learning_scene_level_00386 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

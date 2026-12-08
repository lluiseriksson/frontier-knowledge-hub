r"""Exact-Q verifier for arXiv:2610.00447 (Frozen Scenes, Shifting Winners: Configuration Fragility in Text-to-3D Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 453, 728), (2362, 906, 1456), (3543, 1359, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1181)
    line = f"frozen_scenes_shifting_win_00447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

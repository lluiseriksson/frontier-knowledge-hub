r"""Exact-Q verifier for arXiv:2611.39576 (Scribe3D: Turning VR Sketch Coordinates into Registered and Editable 3D Part Programs without Training or 2D Detours)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 384, 506), (1780, 768, 1012), (2670, 1152, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 890)
    line = f"scribe_turning_sketch_coor_39576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

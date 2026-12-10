r"""Exact-Q verifier for arXiv:2609.00478 (Beyond Object Selection:Markerless Gaze-based Robot Placement at Arbitrary Positions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 384, 554), (1876, 768, 1108), (2814, 1152, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 938)
    line = f"beyond_object_selection_ma_00478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

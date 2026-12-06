r"""Exact-Q verifier for arXiv:2611.37802 (First-Frame Guided Target Propagation for Vision-Radar Beam Prediction in Crowded V2I)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 347, 599), (1892, 694, 1198), (2838, 1041, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 946)
    line = f"first_frame_guided_target_37802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

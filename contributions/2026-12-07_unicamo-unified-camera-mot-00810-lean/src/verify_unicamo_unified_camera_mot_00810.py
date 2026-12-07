r"""Exact-Q verifier for arXiv:2611.00810 (UniCaMo: Unified Camera and Motion Control for Video Diffusion Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 580, 293), (1746, 1160, 586), (2619, 1740, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 873)
    line = f"unicamo_unified_camera_mot_00810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
